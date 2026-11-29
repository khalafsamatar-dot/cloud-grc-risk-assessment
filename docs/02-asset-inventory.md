# Bayfront Ledger: Asset Inventory

> **NIST CSF 2.0 function:** Identify (ID.AM, Asset Management)
> **Scope:** Systems, services and third parties that store, process or control access to customer data.

| # | Asset | Type | Data held / processed | Sensitivity | Owner |
|---|---|---|---|---|---|
| 1 | **RDS database** | AWS service | Customer records: name, address, date of birth, phone, SIN, credit score, annual income, bank account number | High | IT |
| 2 | **S3 storage** | AWS service | Uploaded documents: driver's licence / government ID photos, pay stubs, bank statements | High | IT |
| 3 | **EC2 servers** | AWS service | Process all customer application data and document uploads | High | IT |
| 4 | **Mobile app** | Application | Customer personal information, uploaded documents, login credentials | High | Software Development |
| 5 | **Employee laptops** | Endpoint | Access to internal systems and customer data | High | IT (employees as users) |
| 6 | **Credit bureau** | Third party | Sends name, date of birth, address and SIN; receives credit scores and history | High | Risk & Compliance (vendor risk management) |
| 7 | **Partner bank** | Third party | Loan funding; customer and loan data | High | Risk & Compliance (vendor risk management) |
| 8 | **IAM roles and accounts** | Access control | Control access to all systems and data above | High | IT (privileged access management) |

## Key Observations

- **Every asset is rated High.** Bayfront handles SINs, government ID and banking information, so any compromise creates a real risk of significant harm under PIPEDA. The risk register prioritizes among them by likelihood and impact.
- **IAM roles are the keys to everything.** Over-privileged IAM was a root cause of the 2019 Capital One breach, so privileged access must be limited to a few people and reviewed regularly.
- **Employee access is broader than needed.** Not every employee needs to see every customer's SIN. This is flagged for the risk register under least privilege.
- **Third parties extend the attack surface.** Customer data leaves Bayfront's environment when shared with the credit bureau and partner bank, so vendor risk management is required.
