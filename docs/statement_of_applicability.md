# Statement of Applicability (SoA): PayLoop Fintech

**ISO/IEC 27001:2022, clause 6.1.3 d)** | Version 0.3 | **DRAFT, pending approval by the CISO and management**

> PayLoop is a fictional practice scenario. Statuses come from facts in the scenario; where the scenario
> is silent, the status is **Not assessed** rather than guessed. Control titles are shortened, so check
> wording against your licensed copy of the standard.

## Summary

- Controls in Annex A: **93**
- Applicable: **91** | Not applicable: **2**

| Status | Controls |
|---|---|
| Implemented | 0 |
| Partial | 6 |
| Planned | 34 |
| Not assessed | 51 |
| Not applicable | 2 |

**Status meanings:** *Implemented* = in place and evidenced. *Partial* = exists but has a known gap. *Planned* = in the risk treatment plan with a target date. *Not assessed* = applicable, but current state not yet evidenced. *Not applicable* = excluded, with a reason.

## Applicability by theme

| Theme | Applicable | Not applicable |
|---|---|---|
| Organizational | 37 | 0 |
| People | 8 | 0 |
| Physical | 13 | 1 |
| Technological | 33 | 1 |

## Risk traceability

How many applicable controls treat each risk (from `data/risk_register.csv`). A control ID marked with * is an **analyst addition**: it is not in `data/compliance_mapping.csv` and the author has reviewed and validated it. Unmarked IDs come from the source compliance mapping.

| Risk | Inherent | Controls linked | From source mapping | Analyst additions | Control IDs |
|---|---|---|---|---|---|
| R-001 | 20 | 6 | 4 | 2 | 5.15, 5.17, 5.23*, 8.2, 8.5, 8.9* |
| R-002 | 16 | 5 | 4 | 1 | 5.16, 5.18, 6.5*, 8.2, 8.15 |
| R-003 | 15 | 4 | 3 | 1 | 5.19, 5.20, 5.21*, 5.22 |
| R-004 | 15 | 3 | 3 | 0 | 5.29, 5.30, 8.13 |
| R-005 | 16 | 3 | 3 | 0 | 6.3, 6.8, 8.7 |
| R-006 | 16 | 7 | 5 | 2 | 5.24, 5.25, 5.26, 5.27, 5.28*, 6.8, 8.16* |
| R-007 | 16 | 6 | 3 | 3 | 5.9*, 7.9, 7.10*, 7.14*, 8.1, 8.24 |
| R-008 | 12 | 12 | 0 | 12 | 5.14*, 5.18*, 5.19*, 5.20*, 5.34*, 6.1*, 6.6*, 7.7*, 8.3*, 8.11*, 8.12*, 8.15* |
| R-009 | 12 | 6 | 0 | 6 | 5.3*, 8.4*, 8.25*, 8.28*, 8.31*, 8.32* |
| R-010 | 15 | 6 | 0 | 6 | 5.9*, 5.12*, 5.33*, 5.34*, 8.10*, 8.24* |
| R-011 | 15 | 5 | 0 | 5 | 5.1*, 5.2*, 5.4*, 5.35*, 5.36* |
| R-012 | 12 | 4 | 0 | 4 | 5.5*, 5.26*, 5.31*, 5.34* |
| R-013 | 12 | 2 | 0 | 2 | 5.31*, 5.35* |

Of **69** control-to-risk links, **25** come from the source compliance mapping (which covers R-001 to R-007) and **44** are analyst additions validated by the author.

## Organizational controls

| ID | Control | Applicable | Status | Linked risks | Target | Justification / planned action |
|---|---|---|---|---|---|---|
| 5.1 | Policies for information security | Yes | Partial | R-011* | 6 weeks | Added by analyst, validated by author: R-011. Outdated policies sit in a shared folder; rewrite, approve and set a review cycle |
| 5.2 | Information security roles and responsibilities | Yes | Planned | R-011* | 6 weeks | Added by analyst, validated by author: R-011. RACI designed in Phase 1; needs formal approval |
| 5.3 | Segregation of duties | Yes | Planned | R-009* | 60 days | Added by analyst, validated by author: R-009. Separate approver for production changes |
| 5.4 | Management responsibilities | Yes | Planned | R-011* | 6 weeks | Added by analyst, validated by author: R-011. Board approves risk appetite; management approves risk policy |
| 5.5 | Contact with authorities | Yes | Planned | R-012* | 6 weeks | Added by analyst, validated by author: R-012. Regulator and law-enforcement contacts held in the breach-notification procedure |
| 5.6 | Contact with special interest groups | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.7 | Threat intelligence | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.8 | Information security in project management | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.9 | Inventory of information and other associated assets | Yes | Planned | R-007*, R-010* | 30 days | Added by analyst, validated by author: R-007, R-010. Asset inventory (MDM) and data inventory for ID scans |
| 5.10 | Acceptable use of information and other associated assets | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.11 | Return of assets | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.12 | Classification of information | Yes | Planned | R-010* | 90 days | Added by analyst, validated by author: R-010. Classify customer personal data and national ID scans |
| 5.13 | Labelling of information | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.14 | Information transfer | Yes | Not assessed | R-008* |  | Added by analyst, validated by author: R-008. Assess current state and collect evidence |
| 5.15 | Access control | Yes | Partial | R-001 | 30 days | Source compliance mapping: R-001. Password policy only; enforce MFA and least-privilege IAM |
| 5.16 | Identity management | Yes | Planned | R-002 | 30 days | Source compliance mapping: R-002. Named individual accounts replace the shared admin login |
| 5.17 | Authentication information | Yes | Partial | R-001 | 30 days | Source compliance mapping: R-001. MFA on email only; extend to the AWS console |
| 5.18 | Access rights | Yes | Planned | R-002, R-008* | 30 days | Source compliance mapping: R-002; Added by analyst, validated by author: R-008. Role-based access and quarterly access reviews |
| 5.19 | Information security in supplier relationships | Yes | Planned | R-003, R-008* | 60 days | Source compliance mapping: R-003; Added by analyst, validated by author: R-008. Vendor register with tiers; call center classed High |
| 5.20 | Addressing information security within supplier agreements | Yes | Planned | R-003, R-008* | 60 days | Source compliance mapping: R-003; Added by analyst, validated by author: R-008. Audit rights, breach notice, indemnity and data processing agreement |
| 5.21 | Managing information security in the ICT supply chain | Yes | Not assessed | R-003* |  | Added by analyst, validated by author: R-003. Assess current state and collect evidence |
| 5.22 | Monitoring, review and change management of supplier services | Yes | Planned | R-003 | 60 days | Source compliance mapping: R-003. Obtain SOC 2 or PCI AOC; annual review of critical vendors |
| 5.23 | Information security for use of cloud services | Yes | Not assessed | R-001* |  | Added by analyst, validated by author: R-001. Assess current state and collect evidence |
| 5.24 | Information security incident management planning and preparation | Yes | Planned | R-006 | 6 weeks | Source compliance mapping: R-006. Incident policy, severity matrix, log and templates |
| 5.25 | Assessment and decision on information security events | Yes | Planned | R-006 | 6 weeks | Source compliance mapping: R-006. Triage and classification rules |
| 5.26 | Response to information security incidents | Yes | Planned | R-006, R-012* | 6 weeks | Source compliance mapping: R-006; Added by analyst, validated by author: R-012. Containment, notification and escalation steps |
| 5.27 | Learning from information security incidents | Yes | Planned | R-006 | 6 weeks | Source compliance mapping: R-006. Lessons-learned review and corrective actions |
| 5.28 | Collection of evidence | Yes | Planned | R-006* | 6 weeks | Added by analyst, validated by author: R-006. Back-dated records for the phishing event and lost laptop; preserve logs |
| 5.29 | Information security during disruption | Yes | Planned | R-004 | 60 days | Source compliance mapping: R-004. Define RTO and RPO |
| 5.30 | ICT readiness for business continuity | Yes | Planned | R-004 | 60 days | Source compliance mapping: R-004. Quarterly restore tests and continuity plan |
| 5.31 | Legal, statutory, regulatory and contractual requirements | Yes | Planned | R-012*, R-013* | 6 weeks | Added by analyst, validated by author: R-012, R-013. DPO confirms notification deadlines per country; track bank contract duties |
| 5.32 | Intellectual property rights | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 5.33 | Protection of records | Yes | Planned | R-010* | 90 days | Added by analyst, validated by author: R-010. Retention schedule |
| 5.34 | Privacy and protection of PII | Yes | Planned | R-008*, R-010*, R-012* | 6 weeks | Added by analyst, validated by author: R-008, R-010, R-012. Privacy impact assessment and PII handling rules |
| 5.35 | Independent review of information security | Yes | Planned | R-011*, R-013* | 6 weeks | Added by analyst, validated by author: R-011, R-013. Internal audit under clause 9.2 and bank gap assessment |
| 5.36 | Compliance with policies, rules and standards for information security | Yes | Planned | R-011* | 6 weeks | Added by analyst, validated by author: R-011. Management review and policy compliance checks |
| 5.37 | Documented operating procedures | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |

## People controls

| ID | Control | Applicable | Status | Linked risks | Target | Justification / planned action |
|---|---|---|---|---|---|---|
| 6.1 | Screening | Yes | Not assessed | R-008* |  | Added by analyst, validated by author: R-008. Assess current state and collect evidence |
| 6.2 | Terms and conditions of employment | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 6.3 | Information security awareness, education and training | Yes | Partial | R-005 | 6 weeks | Source compliance mapping: R-005. Training is 14 months old; move to role-based training with phishing simulations |
| 6.4 | Disciplinary process | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 6.5 | Responsibilities after termination or change of employment | Yes | Not assessed | R-002* |  | Added by analyst, validated by author: R-002. Assess current state and collect evidence |
| 6.6 | Confidentiality or non-disclosure agreements | Yes | Not assessed | R-008* |  | Added by analyst, validated by author: R-008. Assess current state and collect evidence |
| 6.7 | Remote working | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 6.8 | Information security event reporting | Yes | Planned | R-005, R-006 | 6 weeks | Source compliance mapping: R-005, R-006. One-click report button and hotline |

## Physical controls

| ID | Control | Applicable | Status | Linked risks | Target | Justification / planned action |
|---|---|---|---|---|---|---|
| 7.1 | Physical security perimeters | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.2 | Physical entry | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.3 | Securing offices, rooms and facilities | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.4 | Physical security monitoring | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.5 | Protecting against physical and environmental threats | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.6 | Working in secure areas | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.7 | Clear desk and clear screen | Yes | Not assessed | R-008* |  | Added by analyst, validated by author: R-008. Assess current state and collect evidence |
| 7.8 | Equipment siting and protection | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.9 | Security of assets off-premises | Yes | Planned | R-007 | 30 days | Source compliance mapping: R-007. Lost-device procedure and remote wipe |
| 7.10 | Storage media | Yes | Not assessed | R-007* |  | Added by analyst, validated by author: R-007 (unencrypted laptop disks; media handling). Assess current state and collect evidence |
| 7.11 | Supporting utilities | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.12 | Cabling security | No | Not applicable |  |  | Assumption to validate: no on-premises server room or data centre; production runs in AWS and office cabling is managed by the building landlord. Review if scope changes. |
| 7.13 | Equipment maintenance | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 7.14 | Secure disposal or re-use of equipment | Yes | Not assessed | R-007* |  | Added by analyst, validated by author: R-007 (unencrypted laptop disks; secure wipe on reuse or disposal). Assess current state and collect evidence |

## Technological controls

| ID | Control | Applicable | Status | Linked risks | Target | Justification / planned action |
|---|---|---|---|---|---|---|
| 8.1 | User endpoint devices | Yes | Planned | R-007 | 30 days | Source compliance mapping: R-007. Full-disk encryption and MDM on all laptops |
| 8.2 | Privileged access rights | Yes | Planned | R-001, R-002 | 30 days | Source compliance mapping: R-001, R-002. Break-glass account, least privilege, vault or PAM |
| 8.3 | Information access restriction | Yes | Planned | R-008* | 60 days | Added by analyst, validated by author: R-008. Remove ID-scan visibility from support views |
| 8.4 | Access to source code | Yes | Planned | R-009* | 60 days | Added by analyst, validated by author: R-009. Protected branches |
| 8.5 | Secure authentication | Yes | Partial | R-001 | 30 days | Source compliance mapping: R-001. MFA on email only; enforce on the AWS console |
| 8.6 | Capacity management | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.7 | Protection against malware | Yes | Not assessed | R-005 |  | Source compliance mapping: R-005. Assess current state and collect evidence |
| 8.8 | Management of technical vulnerabilities | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.9 | Configuration management | Yes | Not assessed | R-001* |  | Added by analyst, validated by author: R-001. Assess current state and collect evidence |
| 8.10 | Information deletion | Yes | Planned | R-010* | 90 days | Added by analyst, validated by author: R-010. Apply the retention schedule to ID scans |
| 8.11 | Data masking | Yes | Planned | R-008* | 60 days | Added by analyst, validated by author: R-008. Mask PII in call center views |
| 8.12 | Data leakage prevention | Yes | Not assessed | R-008* |  | Added by analyst, validated by author: R-008. Assess current state and collect evidence |
| 8.13 | Information backup | Yes | Partial | R-004 | 60 days | Source compliance mapping: R-004. Nightly backups exist but were never restore-tested; add offsite or immutable copies |
| 8.14 | Redundancy of information processing facilities | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.15 | Logging | Yes | Planned | R-002, R-008* | 30 days | Source compliance mapping: R-002; Added by analyst, validated by author: R-008. Enable CloudTrail; log call center sessions |
| 8.16 | Monitoring activities | Yes | Not assessed | R-006* |  | Added by analyst, validated by author: R-006. Assess current state and collect evidence |
| 8.17 | Clock synchronization | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.18 | Use of privileged utility programs | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.19 | Installation of software on operational systems | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.20 | Networks security | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.21 | Security of network services | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.22 | Segregation of networks | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.23 | Web filtering | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.24 | Use of cryptography | Yes | Planned | R-007, R-010* | 30 days | Source compliance mapping: R-007; Added by analyst, validated by author: R-010. Disk encryption and encryption at rest for ID scans |
| 8.25 | Secure development life cycle | Yes | Not assessed | R-009* |  | Added by analyst, validated by author: R-009. Assess current state and collect evidence |
| 8.26 | Application security requirements | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.27 | Secure system architecture and engineering principles | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.28 | Secure coding | Yes | Not assessed | R-009* |  | Added by analyst, validated by author: R-009. Assess current state and collect evidence |
| 8.29 | Security testing in development and acceptance | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.30 | Outsourced development | No | Not applicable |  |  | Assumption to validate: software is developed in-house by PayLoop's six engineers, with no outsourced development. Review if a development supplier is added. |
| 8.31 | Separation of development, test and production environments | Yes | Not assessed | R-009* |  | Added by analyst, validated by author: R-009. Assess current state and collect evidence |
| 8.32 | Change management | Yes | Planned | R-009* | 60 days | Added by analyst, validated by author: R-009. Mandatory peer review and a separate approver |
| 8.33 | Test information | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |
| 8.34 | Protection of information systems during audit testing | Yes | Not assessed |  |  | Baseline control for a payment fintech; no risk linked after review, so assess current state. Assess current state and collect evidence |

## Approval

| Role | Name | Date | Signature |
|---|---|---|---|
| CISO |  |  |  |
| CEO |  |  |  |

## Validation

All checks passed.
