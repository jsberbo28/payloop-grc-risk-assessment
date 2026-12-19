# Phase 1: Governance Setup

## 1.1 Risk appetite statement

> *PayLoop has a low appetite for risks that threaten the confidentiality of customer personal and financial data, the integrity of payment transactions, or compliance with law and partner contracts. Any confirmed exposure of customer personal data, or an unplanned payment outage longer than 4 hours, is outside our tolerance. No risk rated Critical (20 to 25) may remain open beyond 30 days without written approval from the Board. High risks (12 to 19) need a funded treatment plan with an owner and date, and may be accepted by the CEO for no longer than 6 months. We accept Medium risk (6 to 11) where it supports product speed, provided it has an owner and is reviewed quarterly.*

**Why this works:** it states what the company will not tolerate, it ties each score band to a decision-maker and a deadline, and it can be tested. A vague statement such as "we take security seriously" cannot be used to accept or reject a risk.

## 1.2 RACI for risk management

R = Responsible (does the work), A = Accountable (owns the outcome, one per row), C = Consulted, I = Informed.

| **Activity**                                   | **Board**    | **CEO**  | **CISO** | **CTO** | **DPO** | **Risk owner**  | **GRC analyst** |
|------------------------------------------------|--------------|----------|----------|---------|---------|-----------------|-----------------|
| **Draft risk policy, method and appetite**     | I            | I        | A        | C       | C       | I               | R               |
| **Approve risk appetite**                      | A            | R        | C        | C       | C       | I               | I               |
| **Maintain the risk register**                 | I            | I        | A        | C       | C       | C               | R               |
| **Treat individual risks (carry out actions)** | \-           | I        | C        | C       | C       | A / R           | C               |
| **Accept a High or Critical risk**             | A (Critical) | A (High) | C        | C       | C       | R               | I               |
| **Vendor risk assessment**                     | \-           | I        | A        | C       | C       | R (Procurement) | R               |
| **Breach-notification decision**               | I            | A        | C        | C       | R       | I               | C               |
| **Report risk posture to the Board**           | I            | C        | A        | C       | C       | I               | R               |

**Key principle:** the **risk owner** is the person with the authority and budget to fix the risk, usually a business or technology leader. The CISO is accountable for the *process*, and the DPO advises on privacy but does not own technical risks. Security teams must never own every risk, because they cannot fix what they do not control.

## 1.3 Framework choice

| **Framework**                  | **Role in this engagement**                                                                                                                                                                    |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **ISO/IEC 27001:2022**         | Primary framework. The bank requires it. It is certifiable, defines the risk process (clauses 6.1.2 and 6.1.3), and provides the Annex A control catalogue and the Statement of Applicability. |
| **NIST SP 800-30 / ISO 27005** | Assessment method. Gives a repeatable way to identify threats, vulnerabilities, likelihood and impact.                                                                                         |
| **NIST CSF 2.0**               | Board communication and maturity lens. Its six functions (Govern, Identify, Protect, Detect, Respond, Recover) give executives an easy view of coverage.                                       |

Using one framework as the backbone and others as lenses avoids duplicated work. Controls are implemented once and mapped to many requirements.
