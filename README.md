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
| **Statement of Applicability (all 93 Annex A controls)** | `docs/statement_of_applicability.md` |

## Data files (`data/`)
`risk_register.csv` (13 risks) | `assets.csv` | `raci.csv` | `compliance_mapping.csv` |
`vendor_tiers.csv` | `incident_severity_matrix.csv` | `kris.csv` | `roadmap_90_day.csv` | `soa.csv`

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

## Statement of Applicability (SoA)
`data/soa.csv` lists all **93 ISO/IEC 27001:2022 Annex A controls**, each with an applicability decision,
justification, linked risks, implementation status and target date. The readable version is
`docs/statement_of_applicability.md` (draft v0.2, pending approval).

- **91 applicable, 2 not applicable** (7.12 and 8.30, both with written reasons marked as assumptions to validate)
- Status counts: 6 Partial, 34 Planned, 51 Not assessed, 0 Implemented. Controls the scenario does not describe are
  marked *Not assessed* rather than guessed.
- Every one of the 13 risks traces to at least one control.
- **Provenance:** of 80 control-to-risk links, 25 come from the source compliance mapping (R-001 to R-007) and 55 are
  analyst additions, marked with `*` in the report and listed in the `analyst_added_links` column for validation.
  R-008 to R-013 have no source mapping, so all of their links are additions.

```bash
python src/soa_check.py
```
It checks all 93 controls are present once, exclusions are justified, linked risk IDs exist in the register, every
Planned or Partial control has a target date, and the provenance flags match the source compliance mapping.

## Skills demonstrated
Risk appetite and RACI design | asset valuation (CIA) | risk statements (cause, event, impact) |
inherent vs residual scoring | treatment options (mitigate, avoid, transfer, accept) |
ISO 27001 Annex A and NIST CSF mapping | Statement of Applicability | vendor tiering | incident severity and notification |
KRIs and board communication

## Acknowledgements & Project Transparency
Company and Scenario Development :
PayLoop is a fictional fintech company created with AI assistance. Its organizational background, business operations, company setup, and initial risk scenarios were developed for educational and GRC portfolio demonstration purposes.

GRC Assessment and Validation:
The GRC assessment and validation were conducted by the author, drawing upon acquired knowledge, educational background, and completed professional certifications and diplomas.
The author's responsibilities included:
-Risk identification and categorization.
-Risk analysis, including likelihood and impact assessment.
-Risk evaluation and prioritization.
-Risk treatment recommendations.
-Security control selection and evaluation.
-ISO/IEC 27001 framework and control mapping.
-Statement of Applicability (SoA) review and validation.
-Assessment documentation and final verification.

AI tools served as supporting resources throughout the process. Final assessment decisions and validation remained the author's responsibility.

Educational and Professional Development:

The assessment demonstrates the application of knowledge acquired through the author's IT education, completed certifications, diplomas, and independent GRC learning.

Disclaimer: This is an independent educational project and portfolio demonstration. It does not represent a formal audit, independent assurance engagement, or professional compliance assessment of an actual organization.

## License
MIT
