#!/usr/bin/env python3
"""Strict Kickstand v1 corpus & benchmark validator (zero Ergo 0.x kinds allowed)."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "website"))

from taxonomy_v1 import FAMILY_BY_SLUG, ISSUE_TYPE_BY_SLUG  # noqa: E402


def validate_corpus(path: Path) -> list[str]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))
    fam_counts: Counter[str] = Counter()
    type_counts: Counter[str] = Counter()
    total = 0

    for ds in data:
        slug = ds.get("slug", "<unknown>")
        for it in ds.get("items", []):
            total += 1
            iid = it.get("id", "<missing-id>")
            if "kind" in it:
                errors.append(f"{slug}/{iid}: legacy Ergo 'kind' field still present ({it['kind']!r})")
            fam = it.get("family")
            itype = it.get("issue_type")
            if fam not in FAMILY_BY_SLUG:
                errors.append(f"{slug}/{iid}: invalid family {fam!r}")
            if itype not in ISSUE_TYPE_BY_SLUG:
                errors.append(f"{slug}/{iid}: invalid issue_type {itype!r}")
            elif ISSUE_TYPE_BY_SLUG[itype]["family"] != fam:
                errors.append(
                    f"{slug}/{iid}: family {fam!r} does not match issue_type {itype!r} "
                    f"(expected {ISSUE_TYPE_BY_SLUG[itype]['family']!r})"
                )
            if not it.get("source_url"):
                errors.append(f"{slug}/{iid}: missing source_url")
            if not it.get("retrieved"):
                errors.append(f"{slug}/{iid}: missing retrieved date")
            fam_counts[fam or "<none>"] += 1
            type_counts[itype or "<none>"] += 1

    print(f"Validated {len(data)} datasets, {total} items:")
    for fam, cnt in fam_counts.most_common():
        label = FAMILY_BY_SLUG[fam]["label"] if fam in FAMILY_BY_SLUG else fam
        print(f"  {cnt:3d}  {fam:26s} ({label})")
    print(f"Distinct v1 issue/guidance types used: {len(type_counts)} / {len(ISSUE_TYPE_BY_SLUG)}")
    return errors


def validate_eval_cases(cases_dir: Path) -> list[str]:
    errors: list[str] = []
    if not cases_dir.is_dir():
        return [f"Missing eval cases dir: {cases_dir}"]
    files = sorted(cases_dir.glob("*.json"))
    type_counts: Counter[str] = Counter()
    for cf in files:
        c = json.loads(cf.read_text(encoding="utf-8"))
        cid = c.get("id", cf.name)
        fam = c.get("family")
        itype = c.get("issue_type")
        if fam not in FAMILY_BY_SLUG:
            errors.append(f"eval/{cid}: invalid family {fam!r}")
        if itype not in ISSUE_TYPE_BY_SLUG:
            errors.append(f"eval/{cid}: invalid issue_type {itype!r}")
        elif ISSUE_TYPE_BY_SLUG[itype]["family"] != fam:
            errors.append(f"eval/{cid}: family {fam!r} mismatch with issue_type {itype!r}")
        type_counts[itype or "<none>"] += 1
    print(f"Validated {len(files)} open eval cases across {len(type_counts)} v1 issue types.")
    return errors


def main() -> int:
    errs = []
    errs.extend(validate_corpus(REPO_ROOT / "website" / "corpus-data.json"))
    errs.extend(validate_eval_cases(REPO_ROOT / "evals" / "civic-suite-v0" / "cases"))
    if errs:
        print(f"\nFAILED with {len(errs)} error(s):", file=sys.stderr)
        for e in errs[:30]:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("\nPASS: 0 errors (100% Kickstand v1 taxonomy compliant, 0 Ergo 0.x kinds).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
