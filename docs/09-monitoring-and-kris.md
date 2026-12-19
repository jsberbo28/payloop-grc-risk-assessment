# Monitoring and Reporting: How GRC Keeps Running

A register that is built once and never updated is a documentation exercise, not risk management. The cycle continues after the first assessment:

| **Activity**  | **What happens**                                                                                                                               |
|---------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **Monthly**   | Risk owners update action status; the GRC analyst refreshes the register and tracks KRIs; new incidents and audit findings are added as risks. |
| **Quarterly** | CISO reports the top risks, trend and overdue actions to the Board; residual risks are re-scored; accepted risks are re-confirmed.             |
| **On change** | Any new system, vendor, regulation or major incident triggers a risk review.                                                                   |
| **Yearly**    | Full risk assessment, internal audit (ISO 27001 clause 9.2), management review (9.3), and update of the Statement of Applicability.            |

### Key risk indicators (KRIs) to track

| **KRI**                                         | **Target**        | **Frequency** | **Owner**          |
|-------------------------------------------------|-------------------|---------------|--------------------|
| Percent of privileged accounts with MFA         | 100%              | Monthly       | CTO                |
| Laptops with full-disk encryption               | 100%              | Monthly       | Head of IT         |
| Backup restore tests passed                     | 100% each quarter | Quarterly     | CTO                |
| Phishing simulation click rate                  | Below 5%          | Quarterly     | CISO               |
| Critical vendors reviewed in last 12 months     | 100%              | Quarterly     | CISO / Procurement |
| Incidents reported within the target time       | 95% or higher     | Monthly       | CISO               |
| Open High or Critical risks past their due date | 0                 | Monthly       | GRC analyst        |
