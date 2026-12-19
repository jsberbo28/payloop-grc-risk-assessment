# Phase 8: Incident and Breach-Notification Process

## 8.1 What the process must do

- **Detect and report:** every employee knows how to report an event (a one-click report button and a hotline). Reports are logged immediately.

- **Triage and classify:** the security team decides within hours whether it is an event or an incident, assigns a severity, and names an incident lead.

- **Contain:** isolate affected accounts or devices, reset credentials, remote-wipe lost devices.

- **Investigate and preserve evidence:** establish what happened, which data was involved, and how many people are affected. Keep logs and records.

- **Assess legal impact:** the DPO and Legal decide whether personal data is involved and whether notification is required.

- **Notify:** inform the parties in the table below within their deadlines.

- **Recover and learn:** restore services, run a lessons-learned review, update risks and controls, and track corrective actions to closure.

## 8.2 Severity matrix

| **Severity** | **Examples**                                                                        | **Response target**                    | **Informed**                                              |
|--------------|-------------------------------------------------------------------------------------|----------------------------------------|-----------------------------------------------------------|
| Critical     | Confirmed customer data exposure; admin account compromised; payment outage         | Immediate; incident lead within 1 hour | CEO, CTO, DPO, Legal, Board, bank partner as per contract |
| High         | Lost unencrypted device with sensitive data; successful phish with credential theft | Within 4 hours                         | CISO, CTO, DPO, CEO                                       |
| Medium       | Phish clicked, no credentials entered; policy violation                             | Within 1 business day                  | CISO, line manager                                        |
| Low          | Blocked malware, reported suspicious email                                          | Within 3 business days                 | Security team (logged)                                    |

## 8.3 Who must be told

| **Party**                                        | **When**                                                                                              | **Led by**              |
|--------------------------------------------------|-------------------------------------------------------------------------------------------------------|-------------------------|
| Internal leadership (CISO, CTO, DPO, Legal, CEO) | As soon as a High or Critical incident is confirmed                                                   | Incident lead           |
| Data protection regulator                        | Within the legal deadline, commonly around 72 hours from becoming aware; the DPO confirms per country | DPO                     |
| Affected customers                               | Without undue delay when there is a real risk of harm                                                 | DPO with Communications |
| Bank partner                                     | As required by the partnership contract; check the notice period                                      | CISO or CEO             |
| Payment processor and card schemes               | If card or payment data is involved, per their rules                                                  | CISO                    |
| Law enforcement and cyber insurer                | For theft, fraud or extortion; per policy terms                                                       | Legal                   |
| Board                                            | For every Critical incident and for material High incidents                                           | CEO                     |

## 8.4 What to do right now about the two unrecorded events

- **Phishing (3 clicks):** open a back-dated incident record. Check whether the three users entered credentials, reset those passwords, review mailbox rules and sign-in logs for suspicious activity, and block the sending domain.

- **Lost laptop:** open an incident record. Establish what data was on the laptop (customer data, financial reports, saved credentials), disable its accounts, attempt a remote wipe, and let the DPO decide whether notification is required.

- Record both in the incident log with dates, actions and decisions. The log itself becomes audit evidence, and the honest back-filling shows the control is starting to operate.
