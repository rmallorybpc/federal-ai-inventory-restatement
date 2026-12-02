"""Bring the DOJ and VA pilot results into the standard review format.

Run from anywhere:
    python pilot-convert.py

DOJ and VA keep ids across years, so most links come from ids. Pilot
review labels fill in the rows with no id partner.

DOJ: 2024 id found in 2025 = continues (retired if either year says so).
     Other rows take the label from results/doj-pilot/review-2024-labels.csv.
VA:  VA-NNNN in 2024 = VA-24-NNNN in 2025. Same rules. Rows with no id
     partner take the label from results/va-pilot/review-va-2024.csv.

Writes, and never overwrites an existing review file:
  results/doj/review-doj.csv   results/doj/doj-2025-all.csv
  results/va/review-va.csv     results/va/va-2025-all.csv
Applies the analyst decisions of 2026-12-02 (OVERRIDES below).
Prints two lists for spec 1.7: gone or unlabeled rows that were listed
commercial products in 2024, and retired-in-2025 rows that were listed
commercial products in 2024.
"""

import glob
import re
import sys
import warnings
from pathlib import Path

import pandas as pd

warnings.filterwarnings("ignore", category=UserWarning)

ROOT = Path(__file__).resolve().parent

# Analyst decisions of 2026-12-02 (spec 1.7 sweep and unlabeled VA rows).
C17 = "Commercial product used as sold, no 2025 individual entry. Counted as cots under spec 1.7. Analyst decision 2026-12-02"
OVERRIDES = {
    "DOJ-0013": ("cots", "", C17), "DOJ-0026": ("cots", "", C17 + ". 2024 entry said AI features were not in use"),
    "DOJ-0059": ("cots", "", C17 + ". 2024 entry said AI features were not in use"),
    "DOJ-0108": ("cots", "", C17), "DOJ-0115": ("cots", "", C17), "DOJ-0202": ("cots", "", C17),
    "DOJ-0209": ("cots", "", C17), "DOJ-0211": ("cots", "", C17), "DOJ-0241": ("cots", "", C17),
    "VA-130": ("cots", "", C17), "VA-5903": ("cots", "", C17),
    "VA-1200": ("gone", "", "searched: contact center, VET-HOME, situational awareness. Analyst decision 2026-12-02"),
    "VA-2512": ("gone", "", "searched: speech, sentiment, service desk. VA-25-5163 Customer Sentiment rejected. Analyst decision 2026-12-02"),
    "VA-5095": ("gone", "", "searched: feeding, robot, spinal cord. Analyst decision 2026-12-02"),
}


def apply_overrides(rev):
    for i, r in rev.iterrows():
        if r["key_2024"] in OVERRIDES:
            lbl, mk, note = OVERRIDES[r["key_2024"]]
            rev.at[i, "label"], rev.at[i, "matched_2025_key"], rev.at[i, "notes"] = lbl, mk, note
    return rev
AG_FILES = ROOT / "agency-files"
RES = ROOT / "results"
COLS = ["key_2024", "name_2024", "bureau_2024", "stage_2024", "commercial_2024",
        "tier", "label", "matched_2025_key", "notes"]


def clean(v):
    return "" if pd.isna(v) else str(v).strip()


def norm_id(v):
    return re.sub(r"\s+", "", clean(v)).upper().replace("–", "-").replace("—", "-")


def is_retired(v):
    return bool(re.search(r"retired", clean(v), re.I))


def is_listed_commercial(v):
    s = clean(v).lower()
    return bool(s) and not s.startswith("none") and s not in {"no", "n/a", "nan"}


def one(pattern):
    hits = glob.glob(str(pattern))
    if not hits:
        sys.exit(f"missing file: {pattern}")
    return hits[0]


def write(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        print(f"  {path.name} exists, not overwritten. Rename it to write a fresh copy.")
        return
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"  written: {path}")


def report(ag, rev, all25):
    print()
    print(f"{ag}: 2024 rows {len(rev)}   2025 rows {len(all25)}")
    print(rev["label"].replace("", "(blank)").value_counts().to_string())
    gone_c = rev[rev["label"].isin(["gone", ""]) & rev["commercial_2024"].map(is_listed_commercial)]
    print(f"\n  spec 1.7 candidates, gone or blank and a listed commercial product in 2024: {len(gone_c)}")
    for _, r in gone_c.iterrows():
        print(f"    {r['key_2024']}  {r['name_2024'][:45]:45} | {r['commercial_2024'][:60]}")
    ret_c = rev[(rev["label"] == "retired") & ~rev["stage_2024"].map(is_retired)
                & rev["commercial_2024"].map(is_listed_commercial)]
    print(f"\n  retired in 2025 and a listed commercial product in 2024: {len(ret_c)}")
    for _, r in ret_c.iterrows():
        print(f"    {r['key_2024']}  {r['name_2024'][:45]:45} | {r['commercial_2024'][:60]}")


def doj():
    d24 = pd.read_csv(one(AG_FILES / "doj" / "FINAL_2024*"), encoding="utf-8-sig", dtype=str)
    d24 = d24[d24["Use Case Name"].map(clean) != ""].copy()
    appx = next(c for c in d24.columns if c.startswith("Is the AI use case found in Appendix B"))
    a25 = pd.read_csv(RES / "doj-pilot" / "doj-2025-all.csv", encoding="utf-8-sig", dtype=str).fillna("")
    a25["key"] = a25["id"].map(norm_id)
    stage25 = a25.drop_duplicates("key").set_index("key")["development_stage"].to_dict()
    lab = pd.read_csv(RES / "doj-pilot" / "review-2024-labels.csv", encoding="utf-8-sig", dtype=str).fillna("")
    lab["k"] = lab["id_2024"].map(norm_id)
    lab = lab.set_index("k")

    rows = []
    for _, r in d24.iterrows():
        k = norm_id(r["Use Case ID"])
        row = {"key_2024": k, "name_2024": clean(r["Use Case Name"]),
               "bureau_2024": clean(r["Bureau/Component/Division/Branch"]),
               "stage_2024": clean(r["Stage of Development"]), "commercial_2024": clean(r[appx])}
        if is_retired(row["stage_2024"]):
            row.update(tier="id", label="retired", matched_2025_key=k if k in stage25 else "",
                       notes="2024 file lists it as Retired")
        elif k in stage25:
            ret = is_retired(stage25[k])
            row.update(tier="id", label="retired" if ret else "continues", matched_2025_key=k,
                       notes="same id; 2025 file lists it as Retired" if ret else "same id")
        elif k in lab.index:
            x = lab.loc[k]
            lbl = clean(x["label"]).lower() or clean(x["proposed_label"]).lower()
            mk = norm_id(x["matched_2025_id"]) if clean(x["label"]) else norm_id(x["proposed_2025_id"])
            if mk and is_retired(stage25.get(mk, "")) and lbl in {"continues", "renamed"}:
                lbl = "retired"
            row.update(tier="review", label=lbl, matched_2025_key=mk,
                       notes="pilot review. " + clean(x["notes"]) if clean(x["notes"]) else "pilot review")
        else:
            row.update(tier="none", label="", matched_2025_key="", notes="no id partner and no pilot label")
        rows.append(row)
    rev = apply_overrides(pd.DataFrame(rows)[COLS])
    out = a25
    out = out[["key", "use_case_name", "agency_bureau", "development_stage", "problem_solved"]]
    print("\nDOJ files:")
    write(rev, RES / "doj" / "review-doj.csv")
    write(out, RES / "doj" / "doj-2025-all.csv")
    report("DOJ", rev, out)


def va():
    raw = pd.read_excel(one(AG_FILES / "va" / "AI-Use-Case-Inventory-VA_BULK*"), sheet_name=0, header=None, dtype=str)
    d = raw.iloc[4:].dropna(how="all")
    v24 = pd.DataFrame({"id": d[0].map(clean), "name": d[1].map(clean), "bureau": d[3].map(clean),
                        "commercial": d[6].map(clean), "stage": d[9].map(clean)})
    v24 = v24[v24["id"] != ""].reset_index(drop=True)
    a25 = pd.read_csv(RES / "va-pilot" / "va-2025-all.csv", encoding="utf-8-sig", dtype=str).fillna("")
    a25["key"] = a25["id"].map(norm_id)
    stage25 = a25.drop_duplicates("key").set_index("key")["stage"].to_dict()
    lab = pd.read_csv(RES / "va-pilot" / "review-va-2024.csv", encoding="utf-8-sig", dtype=str).fillna("")
    lab["k"] = lab["id_2024"].map(norm_id)
    lab = lab.set_index("k")

    rows = []
    for _, r in v24.iterrows():
        k = norm_id(r["id"])
        num = re.search(r"(\d+)\s*$", k)
        k25 = f"VA-24-{int(num.group(1))}" if num else ""
        row = {"key_2024": k, "name_2024": r["name"], "bureau_2024": r["bureau"],
               "stage_2024": r["stage"], "commercial_2024": r["commercial"]}
        if is_retired(row["stage_2024"]):
            row.update(tier="id", label="retired", matched_2025_key=k25 if k25 in stage25 else "",
                       notes="2024 file lists it as Retired")
        elif k25 in stage25:
            ret = is_retired(stage25[k25])
            row.update(tier="id", label="retired" if ret else "continues", matched_2025_key=k25,
                       notes="id crosswalk; 2025 file lists it as Retired" if ret else "id crosswalk")
        elif k in lab.index:
            x = lab.loc[k]
            row.update(tier="review", label=clean(x["label"]).lower(),
                       matched_2025_key=norm_id(x["matched_2025_id"]), notes=clean(x["notes"]) or "pilot review, not labeled")
        else:
            row.update(tier="none", label="", matched_2025_key="", notes="no id partner and no pilot label")
        rows.append(row)
    rev = apply_overrides(pd.DataFrame(rows)[COLS])
    out = a25.rename(columns={"name": "use_case_name", "bureau": "agency_bureau",
                              "stage": "development_stage", "problem": "problem_solved"})
    out = out[["key", "use_case_name", "agency_bureau", "development_stage", "problem_solved"]]
    print("\nVA files:")
    write(rev, RES / "va" / "review-va.csv")
    write(out, RES / "va" / "va-2025-all.csv")
    report("VA", rev, out)


if __name__ == "__main__":
    doj()
    va()
