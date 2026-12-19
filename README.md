# PayLoop GRC Risk Assessment

A complete, worked **cybersecurity Governance, Risk & Compliance (GRC)** assessment for a fictional fintech,
**PayLoop**. It follows the full lifecycle a GRC analyst performs: governance, scoping, risk identification,
scoring, treatment, compliance mapping, third-party risk, incident response, and board reporting.

> **Note:** PayLoop is a fictional practice scenario. This is a learning and portfolio project, not a real client engagement.
> The original model-answer document is included in `docs/`.

## What's inside

| Area | File(s) |
|---|---|
| Full original document (Word) | `docs/GRC_Risk_Assessment_PayLoop_Model_Answer.docx` |
| Assumptions | `docs/00-assumptions.md` |
| Phase 1: Governance (risk appetite, RACI, frameworks) | `docs/01-governance.md` |
| Phase 2: Scope and asset inventory | `docs/02-scope-and-assets.md` |
| Scoring method (Likelihood x Impact) | `docs/03-scoring-method.md` |
| Phases 3-5: Risk identification, analysis, register | `docs/04-risk-identification-and-register.md` |
| Phase 6: ISO 27001:2022 and NIST CSF 2.0 mapping | `docs/05-compliance-mapping.md` |
| Phase 7: Third-party risk | `docs/06-third-party-risk.md` |
| Phase 8: Incident and breach notification | `docs/07-incident-and-breach-notification.md` |
| Phase 9: Board executive summary and 90-day roadmap | `docs/08-board-executive-summary.md` |
| Monitoring and KRIs | `docs/09-monitoring-and-kris.md` |
| Key lessons | `docs/10-key-lessons.md` |
| Generated summary and heat maps | `docs/generated_report.md` |

## Data files (`data/`)
`risk_register.csv` (13 risks) | `assets.csv` | `raci.csv` | `compliance_mapping.csv` |
`vendor_tiers.csv` | `incident_severity_matrix.csv` | `kris.csv` | `roadmap_90_day.csv`

## Key results
- **13 risks** identified: **1 Critical** (R-001, no MFA on the AWS admin console) and **12 High**
- All 13 are expected to fall to **Medium** residual risk after treatment
- Frameworks: ISO/IEC 27001:2022 (primary), NIST SP 800-30 / ISO 27005 (method), NIST CSF 2.0 (board lens)
- Three audit gaps flagged: no approved risk method or register, weak privileged access, no incident or breach-notification process

## Validation script
`src/register_check.py` reads the register and:
- computes inherent and residual scores (Likelihood x Impact) and rating bands
- confirms residual risk never exceeds inherent risk
- checks every risk has an owner, treatment and target date
- enforces the appetite rule: no Critical risk open beyond 30 days
- regenerates `docs/generated_report.md` with heat maps and a ranked risk list

```bash
python src/register_check.py
python -m unittest discover tests
```
Requires Python 3.9+. No external packages.

## Skills demonstrated
Risk appetite and RACI design | asset valuation (CIA) | risk statements (cause, event, impact) |
inherent vs residual scoring | treatment options (mitigate, avoid, transfer, accept) |
ISO 27001 Annex A and NIST CSF mapping | vendor tiering | incident severity and notification |
KRIs and board communication

## License
MIT
