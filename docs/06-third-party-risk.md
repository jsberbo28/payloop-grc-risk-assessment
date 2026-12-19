# Phase 7: Third-Party Risk

## 7.1 Vendor tiering

| **Tier** | **Criteria**                                                                             | **PayLoop examples**                  | **Minimum oversight**                                                                                                                   |
|----------|------------------------------------------------------------------------------------------|---------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| Critical | Handles card or sensitive data at scale, or an outage stops core services.               | Payment processor / tokenization; AWS | Full assessment before onboarding and yearly; SOC 2 Type II or PCI AOC; right to audit; breach notice within 24 to 72 hours; exit plan. |
| High     | Has access to personal data or production systems, but is not a single point of failure. | Outsourced call center                | Yearly questionnaire plus evidence; access reviews; data processing agreement; on-site or remote audit.                                 |
| Medium   | Limited data access; moderate business impact.                                           | Marketing or HR tools                 | Questionnaire at onboarding; review every 2 years.                                                                                      |
| Low      | No data access and easily replaced.                                                      | Office suppliers                      | Standard contract terms only.                                                                                                           |

## 7.2 Eight assessment questions

- Which independent attestations do you hold (ISO 27001, SOC 2 Type II, PCI DSS AOC)? What is the scope and date of the latest report, and can you share it?

- How is our data encrypted in transit and at rest, and who controls the keys?

- Who in your organization can access our data, and are MFA, least privilege and access logging enforced and reviewed?

- Where is our data stored and processed, including backups, subcontractors and any cross-border transfers?

- What is your incident response process, and how quickly will you notify us of a suspected breach?

- What are your recovery time and recovery point objectives, and how often do you test backups and continuity plans?

- How do you screen, train and supervise staff with access to our data, and what controls prevent data leaving your environment (for example clean desk, DLP, restricted copying)?

- Which subprocessors do you use, how do you assess them, and what happens to our data when the contract ends?

**Result for PayLoop:** the processor is **Critical** and its two-year-old, unreviewed report must be refreshed first. The call center is **High** because of the human-access and cross-border risk, so it needs masked views and strong contract terms.
