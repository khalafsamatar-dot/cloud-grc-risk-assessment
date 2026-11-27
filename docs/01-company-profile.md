# Bayfront Ledger: Company Profile

> **Simulated organization.** Bayfront Ledger is a fictional company created for this portfolio project.

## Overview

| | |
|---|---|
| **Business** | Digital lending app offering personal loans through a mobile app |
| **Headquarters** | Toronto, Ontario |
| **Employees** | ~150 |
| **Customers** | ~250,000 |
| **Cloud provider** | Amazon Web Services (AWS) |

## Regulatory and Contractual Context

- **PIPEDA**: Canada's federal private-sector privacy law, governing how Bayfront collects, uses and protects customers' personal information.
- **OSFI Guideline B-13 (Technology and Cyber Risk Management)**: Bayfront is not a bank, but its Canadian partner bank requires it to meet B-13-aligned standards as a condition of the partnership.

## Cloud Architecture (High Level)

| AWS service | Purpose | Data held |
|---|---|---|
| **EC2** | Servers running the app's backend | Processes customer data |
| **RDS** | Database of customer records | Name, address, date of birth, phone, SIN, credit score, annual income, bank account number |
| **S3** | Storage for uploaded files | Driver's licence photos, pay stubs, bank statements |

## Why This Scenario

In 2019, Capital One suffered an AWS-based breach affecting about 106 million people, including about 6 million Canadians. US regulators cited the bank's failure to perform effective risk assessment before moving to the cloud. This project performs that assessment for Bayfront Ledger.
