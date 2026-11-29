# Cloud GRC Risk Assessment: Bayfront Ledger

A cloud governance, risk and compliance (GRC) assessment of **Bayfront Ledger**, a simulated Toronto-based digital lending fintech running on AWS. The project applies **NIST CSF 2.0** and Canadian requirements (**PIPEDA**, **OSFI B-13**) to identify and prioritize cloud security risks, using the **2019 Capital One AWS breach** as a real-world reference case.

> Bayfront Ledger is a fictional company created for this portfolio project.

## Why This Project

In 2019, a misconfigured web application firewall on AWS let an attacker steal credentials and download data on about 106 million people, including about 6 million Canadians, from Capital One's cloud storage. US regulators fined the bank for failing to perform effective risk assessment before moving to the cloud. This project performs that assessment for a cloud-based fintech.

## Deliverables

| # | Document | NIST CSF 2.0 | Status |
|---|---|---|---|
| 1 | [Company Profile](docs/01-company-profile.md) | Govern | ✅ Complete |
| 2 | [Asset Inventory](docs/02-asset-inventory.md) | Identify (ID.AM) | ✅ Complete |
| 3 | [Risk Register](docs/03-risk-register.md) | Identify (ID.RA) | ✅ v1 complete |
| 4 | Controls and residual risk | Protect / Detect | 🔄 In progress |
| 5 | Security policies and remediation roadmap | Govern / Respond / Recover | ⏳ Planned |
| 6 | Python risk scoring tool | Identify | ⏳ Planned |
| 7 | AWS cloud compliance scanner (Python, CIS Benchmark checks) | Protect / Detect | ⏳ Planned |

## Key Findings So Far

- **Detection is the biggest gap.** Without monitoring on S3 and database access, a breach could go unnoticed for months, as at Capital One.
- **Access is too broad.** Over-permissioned IAM roles and unrestricted employee access drive three of the five top risks, so least privilege is the priority control.
- **Accountability doesn't transfer.** Under PIPEDA, Bayfront stays responsible for customer data shared with third parties such as credit bureaus.

## Frameworks and Tools

NIST CSF 2.0 · PIPEDA · OSFI Guideline B-13 · CIS AWS Foundations Benchmark · AWS (EC2, S3, RDS, IAM) · Python

## Author

**Khalaf Samatar**, Business Technology Management student, Toronto Metropolitan University
