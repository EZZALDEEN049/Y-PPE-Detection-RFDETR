#!/usr/bin/env python3
"""Read-only historical export audit; no extraction, training, or image publication."""
import argparse
import hashlib
import io
import json
import math
import os
import stat
import struct
import tempfile
import time
import zipfile
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

from PIL import Image
import requests

TARGETS = {
    'yolo_v1': 'master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh/1',
    'rf_v2': 'softyyemen/altayyar-0oflt-lafos-qqauz/2',
}
EXPECTED = {'train': 4875, 'valid': 468, 'test': 234}
CLASSES = set('Animal|Child|Face Masks|No Hard Hat|No Safety Boots|Soft Hat|Hard Hat|No Safety Vest|Pants|No Face Mask|No Safety Attire|No Gloves|Gloves|Safety Boots|Safety Vests|Goggles|Persons'.split('|'))
MAX_BYTES = 5 * 1024**3


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def file_hash(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024**2), b''):
            h.update(chunk)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe_name(name):
    p = PurePosixPath(name)
    return bool(name) and not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name


def fetch(target, destination, api_key):
    # The version-specific export endpoint returns the original ZIP download link.
    for _ in range(12):
        with requests.get('https://api.roboflow.com/' + target + '/coco',
                          params={'api_key': api_key}, timeout=(15, 90)) as response:
            response.raise_for_status()
            result = response.json()
        version = result.get('version', {})
        require(version.get('id') == target, 'export version ID mismatch or absent')
        if result.get('ready') is not False and result.get('export', {}).get('link'):
            break
        time.sleep(10)
    else:
        raise ValueError('export not ready')
    export = result['export']
    require(export.get('format', 'coco') == 'coco', 'export format mismatch')
    link = export['link']
    require(urlsplit(link).scheme == 'https', 'non-HTTPS export link')
    # Never attach the API key to the download request or persist the link.
    with requests.get(link, stream=True, timeout=(20, 120)) as response:
        response.raise_for_status()
        size = 0
        with destination.open('wb') as f:
            for chunk in response.iter_content(1024**2):
                size += len(chunk)
                require(size <= MAX_BYTES, 'archive exceeds byte limit')
                f.write(chunk)
    return {'requested_version': target, 'returned_version': version['id'], 'format': 'coco'}


def audit(path, expected=None):
    report = {'archive_sha256': file_hash(path), 'archive_bytes': path.stat().st_size, 'splits': {}}
    indexes = {}
    with zipfile.ZipFile(path) as z:
        members = z.infolist()
        names = [m.filename for m in members]
        require(len(names) == len(set(names)), 'duplicate ZIP members')
        require(all(safe_name(m.filename) and not stat.S_ISLNK(m.external_attr >> 16) for m in members), 'unsafe ZIP member')
        require(sum(m.file_size for m in members) <= MAX_BYTES, 'uncompressed limit exceeded')
        require(z.testzip() is None, 'ZIP CRC failure')
        report['zip_members'] = len(names)
        report['crc_ok'] = True
        image_suffixes = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tif', '.tiff'}
        for split in EXPECTED:
            prefix = split + '/'
            jf = prefix + '_annotations.coco.json'
            require(jf in names, 'missing split COCO JSON: ' + split)
            raw = z.read(jf)
            coco = json.loads(raw)
            images, cats, anns = (coco[k] for k in ('images', 'categories', 'annotations'))
            imap = {x['id']: x for x in images}
            cmap = {x['id']: x['name'] for x in cats}
            require(len(imap) == len(images) and len(cmap) == len(cats) and len(set(cmap.values())) == len(cats), 'duplicate image/category identifiers')
            require(len({a['id'] for a in anns}) == len(anns), 'duplicate annotation IDs')
            grouped = defaultdict(list)
            used = Counter()
            invalid_boxes = outside = 0
            for a in anns:
                require(a['image_id'] in imap and a['category_id'] in cmap, 'orphan annotation reference')
                label = cmap[a['category_id']]
                used[label] += 1
                box = a['bbox']
                require(len(box) == 4 and all(isinstance(v, (int, float)) and math.isfinite(v) for v in box), 'nonfinite/malformed bbox')
                x, y, w, h = box
                im = imap[a['image_id']]
                invalid_boxes += int(w <= 0 or h <= 0)
                outside += int(max(-x, -y, x+w-im['width'], y+h-im['height'], 0) > 1e-6)
                grouped[a['image_id']].append([label, box, a.get('iscrowd', 0), a.get('segmentation')])
            declared = set()
            byte_hashes, pixel_hashes, labeled_hashes = Counter(), Counter(), Counter()
            dim_mismatch = 0
            for im in images:
                fname = im['file_name']
                require(safe_name(fname), 'unsafe COCO image filename')
                member = prefix + fname
                require(member in names and member not in declared, 'missing or repeated declared image')
                declared.add(member)
                data = z.read(member)
                with Image.open(io.BytesIO(data)) as img:
                    rgb = img.convert('RGB')
                    dim_mismatch += int(rgb.size != (im['width'], im['height']))
                    ph = digest(struct.pack('>II', *rgb.size) + rgb.tobytes())
                byte_hashes[digest(data)] += 1
                pixel_hashes[ph] += 1
                labels = sorted(canonical(v).decode() for v in grouped[im['id']])
                labeled_hashes[digest(canonical([ph, labels]))] += 1
            actual = {n for n in names if n.startswith(prefix) and PurePosixPath(n).suffix.lower() in image_suffixes}
            report['splits'][split] = {
                'images': len(images), 'annotations': len(anns), 'coco_sha256': digest(raw),
                'declared_category_names': sorted(cmap.values()), 'class_counts': dict(used),
                'unknown_used_classes': sorted(set(used)-CLASSES), 'dimension_mismatch': dim_mismatch,
                'invalid_boxes': invalid_boxes, 'outside_boxes': outside, 'unreferenced_images': len(actual-declared),
                'expected_count_match': None if expected is None else len(images) == expected[split],
                'duplicate_byte_excess': sum(byte_hashes.values())-len(byte_hashes),
                'duplicate_pixel_excess': sum(pixel_hashes.values())-len(pixel_hashes),
            }
            indexes[split] = (byte_hashes, pixel_hashes, labeled_hashes)
    report['cross_split'] = {}
    for a, b in [('train','valid'), ('train','test'), ('valid','test')]:
        report['cross_split'][a+'_'+b] = {k: len(set(indexes[a][i]) & set(indexes[b][i])) for i,k in enumerate(('byte_hash_overlap','rgb_hash_overlap'))}
    return report, indexes


def compare(a, b):
    return {s: {k: {'equal_multiset': a[s][i] == b[s][i], 'matched_multiplicity': sum((a[s][i]&b[s][i]).values()), 'left_only': sum((a[s][i]-b[s][i]).values()), 'right_only': sum((b[s][i]-a[s][i]).values())} for i,k in enumerate(('image_bytes','decoded_rgb','rgb_plus_annotations'))} for s in EXPECTED}


def self_test():
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        def fixture(path, altered=False, unsafe=False):
            with zipfile.ZipFile(path, 'w') as z:
                for i, split in enumerate(EXPECTED):
                    buf = io.BytesIO()
                    Image.new('RGB', (8,8), (i,2,3)).save(buf, format='PNG')
                    z.writestr(split+'/a.png', buf.getvalue())
                    box = [1,1,2,2] if not (altered and split=='valid') else [1,1,3,2]
                    d = {'images':[{'id':1,'file_name':'a.png','width':8,'height':8}], 'categories':[{'id':1,'name':'Hard Hat'}], 'annotations':[{'id':1,'image_id':1,'category_id':1,'bbox':box}]}
                    z.writestr(split+'/_annotations.coco.json', canonical(d))
                if unsafe:
                    z.writestr('../escape', b'x')
        a,b,c = (root/n for n in ('a.zip','b.zip','unsafe.zip'))
        fixture(a); fixture(b, altered=True); fixture(c, unsafe=True)
        r, ia = audit(a, dict.fromkeys(EXPECTED,1)); _, ib = audit(b)
        assert r['crc_ok'] and all(s['expected_count_match'] for s in r['splits'].values())
        assert compare(ia,ia)['test']['rgb_plus_annotations']['equal_multiset']
        assert compare(ia,ib)['valid']['decoded_rgb']['equal_multiset']
        assert not compare(ia,ib)['valid']['rgb_plus_annotations']['equal_multiset']
        try: audit(c)
        except ValueError: pass
        else: raise AssertionError('unsafe member accepted')
    print('Synthetic archive tests passed; no historical data accessed.')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--self-test', action='store_true')
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    if args.self_test:
        self_test(); return
    require(args.out is not None, 'output path required')
    args.out.parent.mkdir(parents=True, exist_ok=True)
    report = {'targets': TARGETS, 'expected_counts': EXPECTED, 'archives': {}, 'status': 'INCOMPLETE', 'limitations': ['Fresh historical-version exports, not proof of exact training-time ZIP bytes.', 'No near-duplicate or acquisition-family adjudication; E1 cannot pass from this report alone.']}
    try:
        key = os.environ.get('ROBOFLOW_API_KEY')
        require(bool(key), 'missing secret')
        with tempfile.TemporaryDirectory() as tmp:
            indices = {}
            for label,target in TARGETS.items():
                archive = Path(tmp)/(label+'.zip')
                identity = fetch(target,archive,key)
                report['archives'][label], indices[label] = audit(archive, EXPECTED)
                report['archives'][label]['identity'] = identity
            report['comparison'] = compare(indices['yolo_v1'],indices['rf_v2'])
            report['status'] = 'AUDIT_EXECUTED_NOT_E1_PASS'
    except Exception as exc:
        # Exception text can contain signed links or API keys. Do not emit it.
        report['failure_type'] = type(exc).__name__
        raise SystemExit('Historical audit incomplete: ' + type(exc).__name__) from None
    finally:
        args.out.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
