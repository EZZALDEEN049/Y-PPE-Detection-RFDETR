#!/usr/bin/env python3
"""Rebuild exact historical Y-PPE and inspect source license notices; no upload."""
import argparse,json,re
from pathlib import Path
from recovery_probe import rebuild_y
from cpu_preflight import sha

def main():
    p=argparse.ArgumentParser();p.add_argument("--work",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rebuild_y(a.work,a.out)
    location=Path(json.loads((a.work/"meta/y_download_metadata.json").read_text())["dataset_location"])
    hits=[]
    for path in location.rglob("*"):
        if not path.is_file() or path.stat().st_size>200000:continue
        if not re.match(r"(?i)^(readme|license|licence|copyright)",path.name):continue
        content=path.read_text(errors="replace")
        # Only report known license strings, never arbitrary source text or credentials.
        ids=[]
        for pattern,name in [(r"(?i)\bCC\s*BY\s*4\.0\b|creativecommons\.org/licenses/by/4\.0","CC-BY-4.0"),(r"(?i)\bCC\s*BY[- ]NC[- ]SA\s*4\.0\b","CC-BY-NC-SA-4.0"),(r"(?i)\bCC\s*BY[- ]SA\s*4\.0\b","CC-BY-SA-4.0"),(r"(?i)\bCC0\s*1\.0\b","CC0-1.0"),(r"(?i)\bMIT License\b","MIT")]:
            if re.search(pattern,content):ids.append(name)
        hits.append(dict(document_sha256=sha(path),recognized_license_markers=ids))
    report=dict(status="PASS_LOCAL_FROZEN_REBUILD_ONLY",source_project="master-fylfq/altayyar-0oflt-lafos-qqauz-ty5nh",source_version=2,license_notice_evidence=hits,redistribution_rights_confirmed=False,public_project_created=False,uploaded=False,training_started=False)
    (a.out/"source_license_evidence.json").write_text(json.dumps(report,indent=2))
    print((a.out/"dataset_preflight.json").read_text());print(json.dumps(report,indent=2))
if __name__=="__main__":main()
