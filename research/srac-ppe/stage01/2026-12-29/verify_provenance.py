"""Offline audit of three historical *reports*. No image access or field inference."""
from hashlib import sha256
import argparse
import io
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parents[1] / "stage03" / "v1.0" / "design.json"
ARCHIVE = "d0cce7cc974314b40f444734e4d4ce911950d2f416a64e869fec335f83cccc91"
CANDIDATES = "51f8f142914e1982e5be47b102211dfb77a5f4f4e286c18fbe32c88258cede8a"
PAIRS = ("train_valid", "train_test", "valid_test")
SPLITS = ("train", "valid", "test")


def require(condition, what):
    if not condition:
        raise ValueError(what)


def metadata(meta, design):
    """Class names are a set. Their positions do not establish numeric class IDs."""
    cfg = design["inference"]
    counts = meta["source_counts"]
    require(meta["model_id"] == cfg["model"] == "altayyar-0oflt-lafos-qqauz/2", "model ID")
    require(meta["version"] == meta["project"] + "/2" == "softyyemen/" + cfg["model"], "version")
    require(meta["model_type"] == "rfdetr-small" and meta["training_status"] == "finished", "model")
    require(len(counts) == cfg["classes"] == 17, "class count")
    require(cfg["labels"] == ["Persons", "Hard Hat", "No Hard Hat"] and
            set(cfg["labels"]) <= set(counts), "task labels")
    require((cfg["confidence"], cfg["overlap"]) == (0.25, 0.50), "host settings")
    require(sum(counts.values()) == meta["source_annotations"] == 16520, "source annotations")
    for key, expected in (("source", (1625, 468, 234)), ("version", (4875, 468, 234))):
        require(tuple(meta[key + "_splits"][s] for s in SPLITS) == expected, key + " splits")
        require(sum(expected) == meta[key + "_images"], key + " size")
    for key in ("hosted_class_ids_verified", "training_bytes_verified", "production_authorized"):
        require(meta[key] is False, "unsupported assertion")


def read_zip(folder, record):
    """Validate the blob before parsing. Do not extract or display member data."""
    raw = (folder / (str(record["artifact"]) + ".zip")).read_bytes()
    require(len(raw) == record["size_bytes"] and
            sha256(raw).hexdigest() == record["zip_sha256"], "archive integrity")
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        require(archive.testzip() is None, "CRC")
        report = archive.read("report.json")
        require(sha256(report).hexdigest() == record["report_sha256"], "report integrity")
        near = None
        if record["run"] == 47712237430:
            raw_pairs = archive.read("rf_v2_candidates.json")
            require(sha256(raw_pairs).hexdigest() == CANDIDATES, "candidate integrity")
            near = json.loads(raw_pairs)["near"]
        return json.loads(report), near


def audit(folder):
    meta = json.loads((HERE / "provenance.json").read_text(encoding="utf-8"))
    metadata(meta, json.loads(DESIGN.read_text(encoding="utf-8")))
    (one, _), (two, near), (three, _) = [read_zip(folder, r) for r in meta["evidence"]]
    a, b, c = (report["archives"]["rf_v2"] for report in (one, two, three))
    for x in (a, b, c):
        require(x["identity"] == {"requested_version": meta["version"],
                                  "returned_version": meta["version"], "format": "coco"}, "export ID")
        require(x.get("archive_sha256", x.get("sha256")) == ARCHIVE, "reported COCO digest")
        require(x.get("archive_bytes", x.get("bytes")) == 329523979, "reported COCO size")
    require(a["crc_ok"] and b["v1_sha_match"], "historical checks")
    ref = three["archives"]["rf_ref_v3"]
    bridge = three["bridges"]["rf_v2_to_rf_ref_v3"]
    results = {}
    for s in SPLITS:
        z = a["splits"][s]
        require(set(z["class_counts"]) == set(meta["source_counts"]), "active class names")
        require(set(z["declared_category_names"]) == set(z["class_counts"]) | {"objects"}
                and not z["unknown_used_classes"], "declared names")
        require(z["images"] == meta["version_splits"][s] and
                sum(z["class_counts"].values()) == z["annotations"], "split counts")
        require(c["splits"][s] == {k: z[k] for k in ("images", "annotations")}, "split mismatch")
        m = ref["splits"][s]["images"]
        for method in ("byte_sha256", "rgb_sha256"):
            rec = bridge[s][method]
            require(m == rec["common_multiplicity"] == rec["hist_rows_with_any_reference_match"]
                    == rec["ref_rows_with_any_historical_match"], "bridge multiplicity")
        results[s] = dict(**c["splits"][s], matched_multiplicity=m,
                          without_exact_reference=z["images"] - m)
    require(sum(x["annotations"] for x in ref["splits"].values()) == meta["source_annotations"],
            "reference total")
    require(two["dhash_threshold"] == 8, "dHash cutoff")
    pairs = {}
    for pair in PAIRS:
        e, z = a["cross_split"][pair], b["cross_split"][pair]
        for k in ("byte", "rgb"):
            groups = b["exact"][pair][k + "_sha256"]
            require(e[k + "_hash_overlap"] == z["exact_" + k + "_groups"] == len(groups),
                    "overlap mismatch")
        require(sum(z["near_distance_histogram"].values()) == len(near[pair])
                == z["near_candidate_pairs"], "candidate counts")
        pairs[pair] = dict(exact_byte_groups=z["exact_byte_groups"],
                           exact_rgb_groups=z["exact_rgb_groups"], near_candidates=len(near[pair]))
    exact = b["exact"]["train_test"]
    require(len(exact["byte_sha256"]) == len(exact["rgb_sha256"]) == 1, "overlap changed")
    for side in ("left", "right"):
        first = exact["byte_sha256"][0][side]
        require(len(first) == 1 and first == exact["rgb_sha256"][0][side], "different records")
    return dict(scope="Historical report reconciliation only", splits=results, pairs=pairs,
                near_candidates=sum(r["near_candidates"] for r in pairs.values()),
                exact_split_disjointness="FAILED", target_overlap="UNASSESSED",
                historical_eligible_for_F_C_T=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Private directory of numbered Actions ZIPs")
    print(json.dumps(audit(parser.parse_args().folder), indent=2, sort_keys=True))
