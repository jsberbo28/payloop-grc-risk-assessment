# Phase 9: Executive Summary for the Board

**To:** Board of Directors **From:** CISO **Subject:** Information security risk position and 90-day plan

PayLoop has completed its first formal information security risk assessment, which the regional bank requires for the partnership. We identified 13 risks. One is **Critical** and twelve are **High**. None is currently outside our ability to fix, and all are expected to fall to **Medium** once the plan below is complete.

**The five risks that matter most:**

- **Account takeover of our cloud platform.** One stolen admin password could give an attacker control of everything, and two engineers share an admin login. This is our only Critical risk.

- **Backups that may not work.** We back up nightly but have never tested a restore. In a ransomware attack, we might not be able to recover.

- **An unreviewed payment vendor.** Our card-data partner has not had a security review for two years.

- **Staff phishing and no incident process.** Three employees clicked a phishing email and nothing was recorded or investigated.

- **Unencrypted laptops.** A lost finance laptop may have exposed company or customer data, and we may have legal reporting duties.

**Recommended investment:** approve a funded 90-day **Security Foundations Programme** with a named executive sponsor. Its first priority is closing the admin-access gaps within 30 days, followed by proof that we can recover, and the evidence the bank will ask for.

### 90-day roadmap

| **Period**        | **Actions**                                                                                                                                                                                                                                                                     |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Days 1 to 30**  | Enforce MFA on the cloud console and remove shared admin accounts (R-001, R-002). Encrypt all laptops and enable remote wipe (R-007). Open incident records for the phishing event and the lost laptop (R-006). Approve the risk policy and appetite (R-011).                   |
| **Days 31 to 60** | Review the payment processor's security attestation and update contract terms (R-003). Run the first backup restore test (R-004). Launch the incident process and a tabletop exercise (R-006). Start phishing training and limit what call-center staff can see (R-005, R-008). |
| **Days 61 to 90** | Approve and test the breach-notification procedure (R-012). Add change-approval gates (R-009). Complete data classification and encryption review (R-010). Deliver the evidence pack to the bank (R-013) and hold the first quarterly risk review with the Board.               |

**Decisions requested today:** (1) approve the Security Foundations Programme and sponsor, (2) approve the risk appetite and the rule that Critical risks may not remain open beyond 30 days without Board sign-off, (3) agree to report risk status to the Board every quarter.

> **Why this summary works:** it uses plain language, names only five risks, ties each to a business consequence, makes one clear funding request, and ends with decisions. The Board does not need control numbers; the register carries those.
