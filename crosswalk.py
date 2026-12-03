"""Public crosswalk, 2024 to 2025, eight agencies.

Run after restate-eight.py:
    python crosswalk.py

One row per 2024 entry that has a reviewed link: continues, renamed,
merged, retired, or cots. Entries with no 2025 counterpart are not listed.
Only their combined total is printed (spec section 13).

Writes data/crosswalk/crosswalk-2024-2025.csv, which is meant for the public
repo. It never overwrites.

Keys:
  DOJ and VA use the agency's own ids in both years.
  Other agencies use row order within the agency in the OMB files:
  2024_consolidated_ai_inventory_raw_v2.csv and
  2025_individually_reported_AI_use_cases.csv. H24-001 is the first HHS row.
  The OMB 2025 id is given as id_2025 where the agency reported one.
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
P25 = ROOT / "sources" / "2025-Federal-Agency-AI-Use-Case-Inventory" / "Data"
RES = ROOT / "results"
OUT = ROOT / "data" / "crosswalk" / "crosswalk-2024-2025.csv"
AGENCIES = {"DOJ": None, "HHS": "H", "VA": None, "DOI": "D", "NASA": "N", "DOE": "E", "USDA": "U", "DHS": "S"}
LINK = ["continues", "renamed", "merged", "retired", "cots"]


def clean(v):
    return "" if pd.isna(v) else str(v).strip()


def norm_id(v):
    return re.sub(r"\s+", "", clean(v)).upper().replace("–", "-").replace("—", "-")


def short_stage(v):
    v = clean(v)
    return re.sub(r"^[a-z]\)\s*", "", v).split(" – ")[0].split(" - ")[0].strip()


def main():
    if OUT.exists():
        print(f"exists, not overwritten: {OUT}")
        return
    ind = pd.read_csv(P25 / "2025_individually_reported_AI_use_cases.csv", encoding="utf-8-sig", dtype=str)
    ind["ag"] = ind["agency"].fillna("").str.strip().str.upper()
    rows, unmatched, total24 = [], 0, 0
    for ag, px in AGENCIES.items():
        rev = pd.read_csv(RES / ag.lower() / f"review-{ag.lower()}.csv", encoding="utf-8-sig", dtype=str).fillna("")
        rev["label"] = rev["label"].str.strip().str.lower()
        new = ind[ind["ag"] == ag].reset_index(drop=True)
        new["key"] = new["id"].map(norm_id) if px is None else [f"{px}25-{i:03d}" for i in range(1, len(new) + 1)]
        look = new.set_index("key")
        total24 += len(rev)
        keep = rev[rev["label"].isin(LINK)]
        unmatched += len(rev) - len(keep)
        for _, r in keep.iterrows():
            k = clean(r["matched_2025_key"])
            hit = look.loc[k] if k and k in look.index else None
            if isinstance(hit, pd.DataFrame):
                hit = hit.iloc[0]
            rows.append({
                "agency": ag,
                "key_2024": r["key_2024"],
                "name_2024": r["name_2024"],
                "bureau_2024": r.get("bureau_2024", ""),
                "link": r["label"],
                "key_2025": k if hit is not None else "",
                "id_2025": clean(hit["id"]) if hit is not None else "",
                "name_2025": clean(hit["use_case_name"]) if hit is not None else "",
                "bureau_2025": clean(hit["agency_bureau"]) if hit is not None else "",
                "stage_2025": short_stage(hit["development_stage"]) if hit is not None else "",
            })
    cw = pd.DataFrame(rows)
    missing = cw[(cw["key_2025"] == "") & cw["link"].isin(["continues", "renamed", "merged"])]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    cw.to_csv(OUT, index=False, encoding="utf-8-sig")
    print(f"2024 entries: {total24}")
    print(f"linked rows written: {len(cw)}")
    print(cw["link"].value_counts().to_string())
    print(f"rows with a 2025 entry: {(cw['key_2025'] != '').sum()}")
    print(f"no 2025 counterpart, total only: {unmatched}")
    print(f"continues, renamed or merged rows with no 2025 key found (should be 0): {len(missing)}")
    if len(missing):
        print(missing[["agency", "key_2024", "name_2024"]].to_string(index=False))
    print(f"written: {OUT}")


if __name__ == "__main__":
    main()
