# Bayfront Ledger: Risk Register (v1)

> **NIST CSF 2.0 function:** Identify (ID.RA, Risk Assessment)
> **Status:** Version 1, with inherent risk scores. Controls and residual risk will be added in v2.

## Scoring Method

**Risk score = Likelihood × Impact** (maximum 25). Scores are **inherent**, meaning they are rated before any controls are applied.

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Rare | Minor |
| 2 | Unlikely | Small |
| 3 | Possible | Moderate |
| 4 | Likely | Major |
| 5 | Almost certain | Severe (regulatory penalties, mass customer harm) |

**Rating bands:** 15–25 = **High** · 8–14 = **Medium** · 1–7 = **Low**

## Register (sorted by score)

| ID | Risk scenario | Assets affected | L | I | Score | Rating | Rationale |
|---|---|---|---|---|---|---|---|
| R5 | No monitoring or alerting on S3 or database access, so a breach goes undetected for an extended period | S3, RDS, IAM | 5 | 5 | 25 | **High** | With no alerting, any breach is almost certain to go unnoticed, and every day undetected increases the data lost. Capital One learned of its breach from an external tip. |
| R1 | Misconfigured EC2 server exploited (e.g. SSRF) to steal IAM credentials and download customer files from S3 | EC2, IAM, S3 | 4 | 5 | 20 | **High** | Cloud misconfiguration is a common breach cause, and the IAM role is over-permissioned. S3 holds government ID, pay stubs and bank statements for 250,000 customers. This mirrors the 2019 Capital One breach. |
| R2 | Employee falls for a phishing email, giving an attacker access to their laptop and customer data | Employee laptops, RDS | 5 | 4 | 20 | **High** | 150 employees receive phishing attempts daily. Access is limited to one employee's account and is slower than bulk theft, but employees can currently reach all customer records. |
| R4 | Insider misuse: an employee looks up or sells customers' SINs and bank details | RDS, employee laptops | 3 | 4 | 12 | **Medium** | Most employees are trustworthy, but insider incidents occur. Impact is high because support staff can view any customer's record, with no least-privilege restriction. |
| R3 | Credit bureau suffers a breach exposing Bayfront customer data sent to it | Credit bureau (third party) | 2 | 4 | 8 | **Medium** | Credit bureaus invest heavily in security but have been breached before (e.g. Equifax, 2017). Under PIPEDA, Bayfront remains accountable for data transferred to third parties, so customers and regulators will hold Bayfront responsible. |

## Key Findings

1. **Detection is the biggest gap.** Bayfront cannot see attacks in progress, and this amplifies every other risk on the register.
2. **Access is too broad.** Over-permissioned IAM roles (R1) and unrestricted employee access (R2, R4) drive three of the five risks. Least privilege is the most important control to apply.
3. **Accountability does not transfer.** Third-party breaches (R3) still create PIPEDA obligations for Bayfront, so vendor risk management is required.
