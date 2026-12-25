# Cloud GRC Risk Assessment - Bayfront Ledger

This is a personal project where I did a full cloud risk assessment for a made-up fintech called Bayfront Ledger, a Toronto lending app that runs on AWS. I took it from understanding the business and its systems, to scoring the risks, to picking controls, writing policies and planning the fixes. I also built a Python tool that scores the risks and exports the data for a Power BI / Tableau dashboard.

I'm a Business Technology Management student at TMU interested in cloud risk and compliance (GRC). I wanted to practice what a GRC analyst, business analyst and systems analyst actually do, so I applied **NIST CSF 2.0**, **PIPEDA** and **OSFI B-13** to a realistic company.

Note: Bayfront Ledger isn't a real company.

## Why I picked this

I based a lot of this project on the 2019 Capital One breach. A misconfigured firewall on AWS let a hacker grab access keys and download data on around 106 million people, including about 6 million Canadians. What stood out to me was that the regulator fined Capital One for not doing a proper risk assessment before moving to the cloud. So that's what I did here for Bayfront.

## Results

- Found and scored **5 key risks**, 3 of them High
- Picked a control for each one, cutting the total risk score from **85 to 37 (56% lower)** with **0 High risks left**
- Top two fixes: turn on monitoring (CloudTrail + GuardDuty) and lock down IAM permissions, the same gaps behind the Capital One breach

## Project structure

| # | Document | What it covers | NIST CSF 2.0 |
|---|---|---|---|
| 1 | [Company profile](docs/01-company-profile.md) | Who Bayfront is, its data, and the rules it follows | Govern |
| 2 | [Asset inventory](docs/02-asset-inventory.md) | The systems, data and vendors that need protecting | Identify |
| 3 | [Risk register v1](docs/03-risk-register.md) | 5 risks scored before controls | Identify |
| 4 | [Risk register v2](docs/04-risk-register-v2.md) | Controls, residual risk and owners | Protect / Detect |
| 5 | [Security policies](docs/05-security-policies.md) | Access control, incident response, vendor risk | Govern / Respond |
| 6 | [Remediation roadmap](docs/06-remediation-roadmap.md) | 90-day plan with timeline and KPIs | All |
| 7 | [Business requirements](docs/07-business-requirements.md) | Stakeholders, requirements, user stories, process flow | Respond |
| 8 | [System architecture](docs/08-system-architecture.md) | Architecture diagrams, data flow and trust boundaries | Identify |
| 9 | [Risk dashboard](docs/09-dashboard.md) | Power BI / Tableau dashboard from the risk data | Identify |

## Risk calculator (Python)

[`src/risk_calc.py`](src/risk_calc.py) reads the risk register from [`data/risk_register.csv`](data/risk_register.csv), checks the data (scores must be 1-5), scores each risk before and after controls, prints a report with heat maps, and saves [`output/risk_summary.csv`](output/risk_summary.csv) for the dashboard.

```bash
python src/risk_calc.py      # run the calculator
python -m pytest             # run the tests
```

Sample output:

```
ID  Inherent        Residual        Owner                   Phase
R5  25 High          8 Medium       IT / Cloud Security     Days 0-30
R1  20 High          8 Medium       IT / Cloud Security     Days 0-30
R2  20 High          9 Medium       IT + HR                 Days 31-60
R4  12 Medium        6 Low          IT + Risk & Compliance  Days 31-60
R3   8 Medium        6 Low          Risk & Compliance       Days 61-90
Total risk score: 85 -> 37 (56% lower)
High risks: 3 -> 0
```

## What's next

- Build the Power BI / Tableau dashboard and add a screenshot
- Set up a free-tier AWS account and build a Python scanner that checks for the misconfigurations in this assessment (CIS AWS Foundations Benchmark)

## Frameworks and tools

NIST CSF 2.0 · PIPEDA · OSFI B-13 · CIS AWS Foundations Benchmark · AWS (EC2, S3, RDS, IAM, CloudTrail, GuardDuty, KMS) · Python · Power BI / Tableau

## Built by

Khalaf Samatar - BTM student at Toronto Metropolitan University
