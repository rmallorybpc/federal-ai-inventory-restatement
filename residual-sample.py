"""Residual verification sample (brief: Residual verification; spec section 12).

Run after restate-eight.py:
    python residual-sample.py 50      (or 25)

The residual is every active 2025 entry at the eight agencies that has no
reviewed 2024 link and does not meet the research field rule. These are the
entries the restatement counts as new use. This script draws a random sample
of them (seed 20261111) and writes a review file with three 2024 name
candidates from the same agency to start each check.

Writes results/restate/residual-sample-<n>.csv. It never overwrites.
"""

import difflib
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
P25 = ROOT / "sources" / "2025-Federal-Agency-AI-Use-Case-Inventory" / "Data"
RES = ROOT / "results"
AGENCIES = {"DOJ": None, "HHS": "H", "VA": None, "DOI": "D", "NASA": "N", "DOE": "E", "USDA": "U", "DHS": "S"}
LINK = {"continues", "renamed", "merged", "retired", "cots"}
SEED = 20261111


def clean(v):
    return "" if pd.isna(v) else str(v).strip()


def norm_id(v):
    return re.sub(r"\s+", "", clean(v)).upper().replace("–", "-").replace("—", "-")


def cands(name, names24, keys24):
    scored = sorted(((difflib.SequenceMatcher(None, name.lower(), n.lower()).ratio(), k, n)
                     for k, n in zip(keys24, names24)), reverse=True)[:3]
    return [f"{k} {n[:60]} ({s:.2f})" for s, k, n in scored]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    out = RES / "restate" / f"residual-sample-{n}.csv"
    if out.exists():
        print(f"exists, not overwritten: {out}")
        return
    ind = pd.read_csv(P25 / "2025_individually_reported_AI_use_cases.csv", encoding="utf-8-sig", dtype=str)
    ind["ag"] = ind["agency"].fillna("").str.strip().str.upper()
    frames = []
    for ag, px in AGENCIES.items():
        rev = pd.read_csv(RES / ag.lower() / f"review-{ag.lower()}.csv", encoding="utf-8-sig", dtype=str).fillna("")
        rev["label"] = rev["label"].str.strip().str.lower()
        new = ind[ind["ag"] == ag].reset_index(drop=True)
        new["key"] = new["id"].map(norm_id) if px is None else [f"{px}25-{i:03d}" for i in range(1, len(new) + 1)]
        active = ~new["development_stage"].fillna("").str.lower().str.contains("retired")
        linked = set(rev[rev["label"].isin(LINK)]["matched_2025_key"]) - {""}
        science = new["topic_area"].fillna("").str.strip().str.lower() == "science"
        deployed = new["development_stage"].fillna("").str.strip().str.lower() == "deployed"
        res = new[active & ~new["key"].isin(linked) & ~(science & ~deployed)].copy()
        res["agency_code"] = ag
        res["c"] = res["use_case_name"].fillna("").map(lambda s: cands(s, rev["name_2024"], rev["key_2024"]))
        frames.append(res)
    pool = pd.concat(frames, ignore_index=True)
    print(f"residual pool: {len(pool)} entries")
    print(pool["agency_code"].value_counts().to_string())
    s = pool.sample(n=min(n, len(pool)), random_state=SEED)
    sheet = pd.DataFrame({
        "key_2025": s["key"], "agency": s["agency_code"], "name_2025": s["use_case_name"],
        "bureau_2025": s["agency_bureau"], "stage_2025": s["development_stage"], "topic_2025": s["topic_area"],
        "problem_2025": s["problem_solved"].fillna("").str[:300],
        "cand1_2024": s["c"].str[0], "cand2_2024": s["c"].str[1], "cand3_2024": s["c"].str[2],
        "verdict": "", "evidence": "", "notes": ""})
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"\nsampled {len(sheet)} with seed {SEED}")
    print(sheet["agency"].value_counts().to_string())
    print(f"written: {out}")


if __name__ == "__main__":
    main()
