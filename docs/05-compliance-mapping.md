# Phase 6: Compliance Mapping

## 6.1 Top risks mapped to ISO 27001:2022 Annex A and NIST CSF 2.0

| **Risk**                   | **ISO 27001:2022 Annex A controls**                                                                                      | **NIST CSF 2.0**        | **Evidence the auditor will ask for**                                                              |
|----------------------------|--------------------------------------------------------------------------------------------------------------------------|-------------------------|----------------------------------------------------------------------------------------------------|
| R-001                      | 5.15 Access control; 5.17 Authentication information; 8.2 Privileged access rights; 8.5 Secure authentication            | Protect (PR.AA)         | AWS IAM export showing MFA enforced for every user; MFA policy; list of privileged users.          |
| R-002                      | 5.16 Identity management; 5.18 Access rights; 8.2 Privileged access rights; 8.15 Logging                                 | Protect, Detect         | Named-account list; CloudTrail logs enabled; signed quarterly access review; vault or PAM records. |
| R-005                      | 6.3 Awareness, education and training; 6.8 Event reporting; 8.7 Protection against malware                               | Protect (PR.AT)         | Training content and attendance; phishing simulation results; reporting channel in use.            |
| R-006                      | 5.24 Incident planning; 5.25 Event assessment; 5.26 Incident response; 5.27 Learning from incidents; 6.8 Event reporting | Respond (RS.MA), Detect | Incident policy; incident log including back-filled entries; tabletop exercise report.             |
| R-007                      | 8.1 User endpoint devices; 7.9 Off-premises assets; 8.24 Use of cryptography                                             | Protect (PR.DS)         | MDM report showing percent of encrypted devices; lost-device procedure; asset inventory.           |
| R-003 (also bank-critical) | 5.19 Supplier relationships; 5.20 Supplier agreements; 5.22 Monitoring and review of supplier services                   | Govern (GV.SC)          | Vendor register with tiers; SOC 2 or PCI AOC on file; review minutes; contract clauses.            |
| R-004 (also bank-critical) | 8.13 Information backup; 5.29 Security during disruption; 5.30 ICT readiness for continuity                              | Recover (RC), Protect   | Restore test reports; documented RTO and RPO; continuity plan.                                     |

**Also required by the ISO 27001 management system itself:** a defined scope (clause 4.3), an approved information security policy (5.2), a documented risk method and risk assessment (6.1.2), a risk treatment plan and **Statement of Applicability** (6.1.3), internal audit (9.2), and management review (9.3).

## 6.2 Three compliance gaps the bank's auditor will likely flag

| **Gap**                                                                   | **Why the auditor flags it**                                                                                                                      | **Evidence to close it**                                                                                                |
|---------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| 1\. No approved risk method, register or treatment plan                   | ISO 27001 clauses 6.1.2 and 6.1.3 are mandatory. Without them there is no basis for choosing controls or building the Statement of Applicability. | Approved risk methodology, this register with owners and dates, risk treatment plan, signed Statement of Applicability. |
| 2\. Weak privileged access: no MFA on admin console, shared admin account | Annex A 5.15 to 5.18, 8.2 and 8.5. Shared accounts break accountability, and missing MFA is a well-known audit finding.                           | IAM configuration exports, named-account list, vault logs, access review sign-off, change tickets showing the fix date. |
| 3\. No incident management or breach-notification process                 | Annex A 5.24 to 5.27 and 6.8. Two real events (phish and lost laptop) went unrecorded, which proves the process does not operate.                 | Incident policy, incident log with back-filled entries, tabletop exercise report, breach-notification procedure.        |

**Likely next findings:** untested backups (8.13), no supplier review (5.22), stale awareness training (6.3). These appear in the register and are on the roadmap.

> **Evidence principle:** auditors test whether a control is **designed** (it exists on paper) and **operating** (it has run over time). A control implemented last week is designed but not yet proven operating. Be honest about this with the bank and show a dated plan.
