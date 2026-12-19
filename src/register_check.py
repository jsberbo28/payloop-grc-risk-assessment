#!/usr/bin/env python3
"""Validate the PayLoop risk register and generate a summary report.

Checks performed
  - required columns exist and L/I values are integers from 1 to 5
  - inherent and residual scores (L x I) and rating bands are computed
  - residual risk never exceeds inherent risk
  - every risk has an owner, a treatment and a target date
  - appetite rule: no Critical risk may stay open beyond 30 days
"""
import argparse
import csv
import re
from collections import Counter, defaultdict

REQUIRED = ["id", "category", "risk_statement", "asset", "owner", "likelihood", "impact",
            "treatment", "target", "residual_likelihood", "residual_impact", "status"]
BANDS = ["Critical", "High", "Medium", "Low"]


def score(likelihood: int, impact: int) -> int:
    for name, v in (("likelihood", likelihood), ("impact", impact)):
        if not 1 <= v <= 5:
            raise ValueError(f"{name} must be 1-5, got {v}")
    return likelihood * impact


def rating(s: int) -> str:
    if s >= 20:
        return "Critical"
    if s >= 12:
        return "High"
    if s >= 6:
        return "Medium"
    return "Low"


def target_days(text: str):
    """Convert '30 days' or '6 weeks' to days. Returns None if unparseable."""
    m = re.match(r"\s*(\d+)\s*(day|week)", text.lower())
    if not m:
        return None
    n = int(m.group(1))
    return n * 7 if m.group(2) == "week" else n


def load(path: str) -> list:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("Missing columns: " + ", ".join(missing))
        risks = []
        for line, row in enumerate(reader, start=2):
            try:
                row["inherent"] = score(int(row["likelihood"]), int(row["impact"]))
                row["residual"] = score(int(row["residual_likelihood"]), int(row["residual_impact"]))
            except ValueError as e:
                raise ValueError(f"Line {line} ({row.get('id', '?')}): {e}") from e
            row["inherent_rating"] = rating(row["inherent"])
            row["residual_rating"] = rating(row["residual"])
            risks.append(row)
    return risks


def validate(risks: list) -> list:
    problems = []
    seen = set()
    for r in risks:
        if r["id"] in seen:
            problems.append(f"{r['id']}: duplicate ID")
        seen.add(r["id"])
        if r["residual"] > r["inherent"]:
            problems.append(f"{r['id']}: residual ({r['residual']}) is higher than inherent ({r['inherent']})")
        for col in ("owner", "treatment", "target"):
            if not r[col].strip():
                problems.append(f"{r['id']}: missing {col}")
        if r["inherent_rating"] == "Critical":
            days = target_days(r["target"])
            if days is None or days > 30:
                problems.append(f"{r['id']}: Critical risk target '{r['target']}' breaks the 30-day appetite rule")
    return problems


def heat_map(risks: list, lkey: str, ikey: str) -> str:
    cells = defaultdict(list)
    for r in risks:
        cells[(int(r[lkey]), int(r[ikey]))].append(r["id"])
    labels = {5: "5 Almost certain", 4: "4 Likely", 3: "3 Possible", 2: "2 Unlikely", 1: "1 Rare"}
    out = ["| Likelihood / Impact | 1 | 2 | 3 | 4 | 5 |", "|---|---|---|---|---|---|"]
    for l in range(5, 0, -1):
        row = [", ".join(cells.get((l, i), [])) or "" for i in range(1, 6)]
        out.append(f"| **{labels[l]}** | " + " | ".join(row) + " |")
    return "\n".join(out)


def report(risks: list, problems: list) -> str:
    inh = Counter(r["inherent_rating"] for r in risks)
    res = Counter(r["residual_rating"] for r in risks)
    out = ["# PayLoop Risk Register: Generated Summary", "",
           f"Risks in register: **{len(risks)}**", "",
           "## Rating summary", "| Rating | Inherent | Residual |", "|---|---|---|"]
    out += [f"| {b} | {inh.get(b, 0)} | {res.get(b, 0)} |" for b in BANDS]
    out += ["", "## Inherent heat map (risk IDs)", heat_map(risks, "likelihood", "impact"),
            "", "## Residual heat map (risk IDs)", heat_map(risks, "residual_likelihood", "residual_impact"),
            "", "## Risks ranked by inherent score",
            "| ID | Category | Owner | Inherent | Residual | Treatment | Target |",
            "|---|---|---|---|---|---|---|"]
    for r in sorted(risks, key=lambda x: (-x["inherent"], x["id"])):
        out.append(f"| {r['id']} | {r['category']} | {r['owner']} | {r['inherent']} {r['inherent_rating']} | "
                   f"{r['residual']} {r['residual_rating']} | {r['treatment']} | {r['target']} |")
    out += ["", "## Validation", ""]
    out += [f"- {p}" for p in problems] if problems else ["All checks passed."]
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("register", nargs="?", default="data/risk_register.csv")
    ap.add_argument("-o", "--output", default="docs/generated_report.md")
    args = ap.parse_args()
    risks = load(args.register)
    problems = validate(risks)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report(risks, problems))
    print(f"{len(risks)} risks checked, {len(problems)} problem(s). Report: {args.output}")
    for p in problems:
        print(" -", p)
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()
