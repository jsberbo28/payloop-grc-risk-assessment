#!/usr/bin/env python3
"""Validate the PayLoop Statement of Applicability (SoA) and generate its report.

Checks performed
  - all 93 ISO/IEC 27001:2022 Annex A controls are present exactly once
  - every control is marked applicable (Yes/No) with a valid status
  - every exclusion (No) has a written justification
  - every linked risk ID exists in the risk register
  - every control cited in compliance_mapping.csv is applicable and linked to that risk
  - every Planned or Partial control has a linked risk and a target date
  - analyst_added_links lists exactly the links NOT supported by compliance_mapping.csv (provenance)
  - every analyst-added link has been validated by the author (validation column filled)
"""
import argparse
import csv
import re
from collections import Counter, defaultdict

EXPECTED = ([f"5.{i}" for i in range(1, 38)] + [f"6.{i}" for i in range(1, 9)] +
            [f"7.{i}" for i in range(1, 15)] + [f"8.{i}" for i in range(1, 35)])
STATUSES = ["Implemented", "Partial", "Planned", "Not assessed", "Not applicable"]
THEMES = ["Organizational", "People", "Physical", "Technological"]


def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mapped_links(mapping):
    """Risk ID -> set of control IDs cited in the source compliance mapping."""
    out = {}
    for m in mapping:
        for rid in re.findall(r"R-\d{3}", m["risk"]):
            out.setdefault(rid, set()).update(re.findall(r"\b([5-8]\.\d{1,2})\b", m["iso27001_2022_annex_a"]))
    return out


def validate(soa, register_ids, mapping):
    problems, seen = [], Counter(r["control_id"] for r in soa)
    for cid in EXPECTED:
        if seen[cid] == 0:
            problems.append(f"{cid}: missing from the SoA")
    for cid, n in seen.items():
        if n > 1:
            problems.append(f"{cid}: listed {n} times")
        if cid not in EXPECTED:
            problems.append(f"{cid}: not an Annex A control ID")
    by_id = {r["control_id"]: r for r in soa}
    for r in soa:
        cid = r["control_id"]
        if r["applicable"] not in ("Yes", "No"):
            problems.append(f"{cid}: applicable must be Yes or No")
        if r["implementation_status"] not in STATUSES:
            problems.append(f"{cid}: invalid status '{r['implementation_status']}'")
        if r["applicable"] == "No":
            if not r["justification"].strip():
                problems.append(f"{cid}: exclusion has no justification")
            if r["implementation_status"] != "Not applicable":
                problems.append(f"{cid}: excluded control must have status Not applicable")
        elif r["implementation_status"] == "Not applicable":
            problems.append(f"{cid}: applicable control cannot have status Not applicable")
        links = [x for x in r["linked_risks"].split(";") if x]
        for rid in links:
            if rid not in register_ids:
                problems.append(f"{cid}: linked risk {rid} is not in the register")
        if r["implementation_status"] in ("Planned", "Partial"):
            if not links:
                problems.append(f"{cid}: {r['implementation_status']} control has no linked risk")
            if not r["target"].strip():
                problems.append(f"{cid}: {r['implementation_status']} control has no target date")
    src = mapped_links(mapping)
    for r in soa:
        links = [x for x in r["linked_risks"].split(";") if x]
        expected = {x for x in links if r["control_id"] not in src.get(x, set())}
        recorded = {x for x in r.get("analyst_added_links", "").split(";") if x}
        if recorded and not r.get("validation", "").strip():
            problems.append(f"{r['control_id']}: analyst-added link has no validation record")
        if expected != recorded:
            problems.append(f"{r['control_id']}: analyst_added_links should be "
                            f"{sorted(expected) or 'empty'} but is {sorted(recorded) or 'empty'}")
    for m in mapping:
        rids = re.findall(r"R-\d{3}", m["risk"])
        for cid in re.findall(r"\b([5-8]\.\d{1,2})\b", m["iso27001_2022_annex_a"]):
            row = by_id.get(cid)
            if row is None:
                continue
            if row["applicable"] != "Yes":
                problems.append(f"{cid}: cited in compliance mapping but not applicable")
            for rid in rids:
                if rid not in row["linked_risks"].split(";"):
                    problems.append(f"{cid}: compliance mapping cites {rid} but the SoA does not link it")
    return problems


def mark(r):
    added = {x for x in r["analyst_added_links"].split(";") if x}
    return ", ".join(x + ("*" if x in added else "") for x in r["linked_risks"].split(";") if x)


def report(soa, register, problems, mapping):
    app = [r for r in soa if r["applicable"] == "Yes"]
    st = Counter(r["implementation_status"] for r in soa)
    o = ["# Statement of Applicability (SoA): PayLoop Fintech", "",
         "**ISO/IEC 27001:2022, clause 6.1.3 d)** | Version 0.3 | **DRAFT, pending approval by the CISO and management**", "",
         "> PayLoop is a fictional practice scenario. Statuses come from facts in the scenario; where the scenario",
         "> is silent, the status is **Not assessed** rather than guessed. Control titles are shortened, so check",
         "> wording against your licensed copy of the standard.", "",
         "## Summary", "",
         f"- Controls in Annex A: **{len(soa)}**",
         f"- Applicable: **{len(app)}** | Not applicable: **{len(soa) - len(app)}**", "",
         "| Status | Controls |", "|---|---|"]
    o += [f"| {s} | {st.get(s, 0)} |" for s in STATUSES]
    o += ["", "**Status meanings:** *Implemented* = in place and evidenced. *Partial* = exists but has a known gap. "
          "*Planned* = in the risk treatment plan with a target date. *Not assessed* = applicable, but current state "
          "not yet evidenced. *Not applicable* = excluded, with a reason.", "",
          "## Applicability by theme", "", "| Theme | Applicable | Not applicable |", "|---|---|---|"]
    for t in THEMES:
        rows = [r for r in soa if r["theme"] == t]
        a = sum(1 for r in rows if r["applicable"] == "Yes")
        o.append(f"| {t} | {a} | {len(rows) - a} |")
    o += ["", "## Risk traceability", "",
          "How many applicable controls treat each risk (from `data/risk_register.csv`). "
          "A control ID marked with * is an **analyst addition**: it is not in `data/compliance_mapping.csv` "
          "and the author has reviewed and validated it. Unmarked IDs come from the source compliance mapping.", "",
          "| Risk | Inherent | Controls linked | From source mapping | Analyst additions | Control IDs |",
          "|---|---|---|---|---|---|"]
    link, added = defaultdict(list), defaultdict(set)
    for r in app:
        for rid in [x for x in r["linked_risks"].split(";") if x]:
            link[rid].append(r["control_id"])
        for rid in [x for x in r["analyst_added_links"].split(";") if x]:
            added[rid].add(r["control_id"])
    for rr in register:
        ids = link.get(rr["id"], [])
        add = added.get(rr["id"], set())
        o.append(f"| {rr['id']} | {int(rr['likelihood']) * int(rr['impact'])} | {len(ids)} | {len(ids) - len(add)} | "
                 f"{len(add)} | {', '.join(i + ('*' if i in add else '') for i in ids)} |")
    total = sum(len(v) for v in link.values())
    extra = sum(len(v) for v in added.values())
    o += ["", f"Of **{total}** control-to-risk links, **{total - extra}** come from the source compliance mapping "
              f"(which covers R-001 to R-007) and **{extra}** are analyst additions validated by the author."]
    for t in THEMES:
        o += ["", f"## {t} controls", "",
              "| ID | Control | Applicable | Status | Linked risks | Target | Justification / planned action |",
              "|---|---|---|---|---|---|---|"]
        for r in soa:
            if r["theme"] != t:
                continue
            text = r["justification"] if r["applicable"] == "No" else r["justification"] + ". " + r["planned_action"]
            o.append(f"| {r['control_id']} | {r['control_name']} | {r['applicable']} | {r['implementation_status']} | "
                     f"{mark(r)} | {r['target']} | {text} |")
    o += ["", "## Approval", "", "| Role | Name | Date | Signature |", "|---|---|---|---|",
          "| CISO |  |  |  |", "| CEO |  |  |  |", "",
          "## Validation", ""]
    o += [f"- {p}" for p in problems] if problems else ["All checks passed."]
    return "\n".join(o) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--soa", default="data/soa.csv")
    ap.add_argument("--register", default="data/risk_register.csv")
    ap.add_argument("--mapping", default="data/compliance_mapping.csv")
    ap.add_argument("-o", "--output", default="docs/statement_of_applicability.md")
    a = ap.parse_args()
    soa, register, mapping = load_csv(a.soa), load_csv(a.register), load_csv(a.mapping)
    problems = validate(soa, {r["id"] for r in register}, mapping)
    with open(a.output, "w", encoding="utf-8") as f:
        f.write(report(soa, register, problems, mapping))
    print(f"{len(soa)} controls checked, {len(problems)} problem(s). Report: {a.output}")
    for p in problems:
        print(" -", p)
    raise SystemExit(1 if problems else 0)


if __name__ == "__main__":
    main()
