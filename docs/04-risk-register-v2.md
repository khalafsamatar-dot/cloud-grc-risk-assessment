# Risk Register (v2) - Controls and Residual Risk

In v1 I scored each risk before any controls (inherent risk). In this version I picked a control for each risk and re-scored it assuming the control is in place (residual risk). The goal is to show what Bayfront should fix and how much each fix actually lowers the risk.

The source data is in [`data/risk_register.csv`](../data/risk_register.csv). The scores here are calculated by [`src/risk_calc.py`](../src/risk_calc.py).

## Results at a glance

- Total risk score drops from **85 to 37** (56% lower)
- High risks drop from **3 to 0**
- The two things to fix first are monitoring (R5) and IAM permissions (R1), both in the first 30 days

## Register

| ID | Risk | Inherent | Control | Residual | Owner | Phase |
|---|---|---|---|---|---|---|
| R5 | No monitoring or alerts on S3 or the database | 25 High | CloudTrail in all regions with S3 data events, database audit logging on RDS, GuardDuty, alerts routed to on-call security | 8 Medium | IT / Cloud Security | Days 0-30 |
| R1 | Misconfigured EC2 lets an attacker steal IAM keys and pull S3 files | 20 High | Least-privilege IAM roles, enforce IMDSv2, S3 Block Public Access, KMS encryption with a restricted key policy | 8 Medium | IT / Cloud Security | Days 0-30 |
| R2 | Employee clicks a phishing email and the attacker gets into their laptop | 20 High | Phishing-resistant MFA, security awareness training with phishing simulations, email filtering | 9 Medium | IT + HR | Days 31-60 |
| R4 | Employee misuses access to look up or sell customer SINs | 12 Medium | Role-based access with masked SINs for support staff, access logging, quarterly access reviews | 6 Low | IT + Risk & Compliance | Days 31-60 |
| R3 | Credit bureau is breached and our customer data leaks | 8 Medium | Vendor risk assessment (SOC 2 review), 72-hour breach notice in the contract, stop sending SIN where it isn't needed | 6 Low | Risk & Compliance | Days 61-90 |

## Why I scored the residual risk this way

**R5 - Monitoring (25 -> 8).** CloudTrail records activity in the AWS account and, with S3 data events turned on, who downloaded what from S3. It doesn't see queries inside the database, so RDS needs its own audit logging. GuardDuty looks for unusual activity, like one role suddenly pulling a lot of files. With alerts going to someone on call, a breach is unlikely to go unnoticed (likelihood 5 -> 2). Impact only drops to 4, not lower, because data can still be taken before someone responds. Catching it in hours instead of months is still a huge difference.

**R1 - Cloud misconfiguration (20 -> 8).** This is the Capital One fix. Least privilege means the web server's role can't read customer files at all. IMDSv2 blocks the metadata trick the Capital One attacker used (SSRF). KMS encryption with a restricted key policy means that even with stolen keys, the attacker can't decrypt the files unless the role is allowed to use the key. Likelihood drops to 2. Impact stays at 4 because S3 still holds sensitive files if everything else fails.

**R2 - Phishing (20 -> 9).** Training lowers how often people click, but it never gets to zero, so likelihood only drops to 3. The bigger change is impact: with MFA, a stolen password alone doesn't get the attacker in, and with least privilege (R4's control) one account can't see everything. That's why impact drops to 3. This is the only risk where the residual likelihood stays at 3, because people are always the hardest part to control.

**R4 - Insider misuse (12 -> 6).** Support staff only see the last 3 digits of a SIN, so there's much less to steal. Access logging plus quarterly reviews means misuse is likely to get caught, which also discourages it. Likelihood 3 -> 2, impact 4 -> 3.

**R3 - Vendor breach (8 -> 6).** Bayfront can't control the credit bureau's security, so likelihood stays at 2. What it can control is how much data it shares and how fast it hears about a breach. Sending less data (no SIN where it isn't needed) lowers the impact from 4 to 3. This is the smallest drop on the register, and that's expected: with third parties, you manage the risk, you don't remove it.

## Mapping to NIST CSF 2.0

| NIST function | Risks | What the control covers |
|---|---|---|
| Govern (GV.SC - supply chain) | R3 | Vendor assessments and contract terms |
| Protect (PR.AA - access control) | R1, R2, R4 | Least privilege, MFA, role-based access |
| Protect (PR.DS - data security) | R1 | Encryption and blocking public access |
| Protect (PR.AT - awareness and training) | R2 | Phishing training and simulations |
| Detect (DE.CM - continuous monitoring) | R4, R5 | Logging, GuardDuty, alerts |

## What's left (accepted risk)

None of the residual scores are High, which is Bayfront's target. The three Medium risks (R1, R2, R5) are accepted for now but should be reviewed every quarter. R2 is the one to watch, since phishing never fully goes away.
