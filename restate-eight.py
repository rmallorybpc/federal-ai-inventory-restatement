"""Eight-agency restatement on the 2024 ruler.

Run from anywhere, after pilot-convert.py:
    python restate-eight.py

Agencies: DOJ, HHS, VA, DOI, NASA, DOE, USDA, DHS.
2024 side: results/<agency>/review-<agency>.csv (one row per 2024 entry).
2025 side: the OMB 2025 individual file, same order the matcher used.

Steps, applied in this order to the 2025 count:
  1. Published: all 2024 entries against all 2025 entries.
  2. Active: retired entries removed from each year's own count.
  3. Commercial products: 2024 entries labeled cots are added back to 2025,
     because 2024 rules counted them individually.
  4. Consolidation: merged 2024 entries are split back out, so 2025 is
     counted at 2024 granularity (merged rows minus their 2025 targets).
  5. Software list entries: active 2025 entries with no 2024 link whose
     benefits field says AI was automatically integrated into the product
     without an identified benefit are removed. They are not use cases.
  6. Research scope: active 2025 entries with no 2024 link that meet the
     field rule (topic Science, not Deployed) are removed, because 2024
     rules excluded research.
Step 6 also runs at the judgment bounds for NASA and DOE (spec 1.5).

Writes results/restate/restate-eight.csv (per agency, private) and prints
the eight-agency totals, which are the publishable figures.
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
P25 = ROOT / "sources" / "2025-Federal-Agency-AI-Use-Case-Inventory" / "Data"
RES = ROOT / "results"
AGENCIES = {"DOJ": None, "HHS": "H", "VA": None, "DOI": "D", "NASA": "N", "DOE": "E", "USDA": "U", "DHS": "S"}
LINK = {"continues", "renamed", "merged", "retired", "cots"}
# Judgment shares of the reviewed pool labeled research (two raters, spec 1.5).
SOFTWARE_LIST = "automatically integrated into the product without an identified benefit"
JUDGMENT = {"NASA": (13 / 20, 15 / 20), "DOE": (5 / 20, 18 / 20)}


def clean(v):
    return "" if pd.isna(v) else str(v).strip()


def norm_id(v):
    return re.sub(r"\s+", "", clean(v)).upper().replace("–", "-").replace("—", "-")


def retired(v):
    return "retired" in clean(v).lower()


def pct(new, old):
    return (new / old - 1) * 100


def main():
    ind = pd.read_csv(P25 / "2025_individually_reported_AI_use_cases.csv", encoding="utf-8-sig", dtype=str)
    ind["ag"] = ind["agency"].fillna("").str.strip().str.upper()
    rows = []
    for ag, px in AGENCIES.items():
        rev = pd.read_csv(RES / ag.lower() / f"review-{ag.lower()}.csv", encoding="utf-8-sig", dtype=str).fillna("")
        rev["label"] = rev["label"].str.strip().str.lower()
        new = ind[ind["ag"] == ag].reset_index(drop=True)
        new["key"] = new["id"].map(norm_id) if px is None else [f"{px}25-{i:03d}" for i in range(1, len(new) + 1)]
        new["ret"] = new["development_stage"].map(retired)

        n24, n25 = len(rev), len(new)
        ret24 = int(rev["stage_2024"].map(retired).sum())
        a24, a25 = n24 - ret24, int((~new["ret"]).sum())
        cots = int((rev["label"] == "cots").sum())
        m = rev[rev["label"] == "merged"]
        consol = len(m) - m["matched_2025_key"].replace("", pd.NA).dropna().nunique()
        linked = set(rev[rev["label"].isin(LINK)]["matched_2025_key"]) - {""}
        pool = new[~new["ret"] & ~new["key"].isin(linked)]
        sw_mask = pool["benefits"].fillna("").str.lower().str.contains(SOFTWARE_LIST)
        sci_mask = ((pool["topic_area"].fillna("").str.strip().str.lower() == "science")
                    & (pool["development_stage"].fillna("").str.strip().str.lower() != "deployed"))
        software = int((sw_mask & ~sci_mask).sum())
        rule = int(((pool["topic_area"].fillna("").str.strip().str.lower() == "science")
                    & (pool["development_stage"].fillna("").str.strip().str.lower() != "deployed")).sum())
        lo = hi = rule
        if ag in JUDGMENT:
            j = [round(len(pool) * s) for s in JUDGMENT[ag]]
            lo, hi = min([rule] + j), max([rule] + j)
        unsure = int((rev["label"] == "unsure").sum()) + int((rev["label"] == "").sum())
        rows.append({"agency": ag, "n24": n24, "n25": n25, "ret24": ret24, "a24": a24, "a25": a25,
                     "cots": cots, "consol": consol, "software": software, "pool": len(pool), "scope_rule": rule,
                     "scope_lo": lo, "scope_hi": hi, "gone": int((rev["label"] == "gone").sum()),
                     "unlabeled_or_unsure": unsure})

    df = pd.DataFrame(rows)
    df["published_growth"] = pct(df["n25"], df["n24"]).round(1)
    df["restated_growth_rule"] = pct(df["a25"] + df["cots"] + df["consol"] - df["software"] - df["scope_rule"], df["a24"]).round(1)
    (RES / "restate").mkdir(parents=True, exist_ok=True)
    df.to_csv(RES / "restate" / "restate-eight.csv", index=False)

    t = df.sum(numeric_only=True)
    print(f"agencies: {', '.join(df['agency'])}")
    print(f"2024 entries {int(t.n24)}   2025 entries {int(t.n25)}")
    print(f"unlabeled or unsure 2024 rows: {int(t.unlabeled_or_unsure)}")
    print()
    steps = []
    g = pct(t.n25, t.n24); steps.append(("1. published", t.n25, t.n24, g))
    g = pct(t.a25, t.a24); steps.append(("2. retired removed, both years", t.a25, t.a24, g))
    c25 = t.a25 + t.cots; steps.append(("3. commercial products added back", c25, t.a24, pct(c25, t.a24)))
    k25 = c25 + t.consol; steps.append(("4. consolidation split back out", k25, t.a24, pct(k25, t.a24)))
    w25 = k25 - t.software; steps.append(("5. software list entries removed", w25, t.a24, pct(w25, t.a24)))
    s25 = w25 - t.scope_rule; steps.append(("6. research scope removed, field rule", s25, t.a24, pct(s25, t.a24)))
    prev = None
    print(f"{'step':40} {'2025':>6} {'2024':>6} {'growth':>8} {'change':>8}")
    for name, n, b, gr in steps:
        ch = "" if prev is None else f"{gr - prev:+.1f}"
        print(f"{name:40} {int(n):6} {int(b):6} {gr:7.1f}% {ch:>8}")
        prev = gr
    lo25, hi25 = w25 - t.scope_hi, w25 - t.scope_lo
    print()
    print(f"restated growth, 2024 ruler: {pct(s25, t.a24):.1f}% under the field rule")
    print(f"range across the research scope judgment bounds: {pct(lo25, t.a24):.1f}% to {pct(hi25, t.a24):.1f}%")
    print(f"gone, no record: {int(t.gone)} of {int(t.n24)} 2024 entries ({t.gone / t.n24:.1%}), aggregate only")
    print(f"written: {RES / 'restate' / 'restate-eight.csv'} (per agency, keep private)")


if __name__ == "__main__":
    main()
