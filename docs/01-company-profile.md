# Company Profile - Bayfront Ledger

Bayfront Ledger is a made-up company I created for this project.

## Basics

- What it does: personal loans through a mobile app
- Location: Toronto, Ontario
- Employees: about 150
- Customers: about 250,000
- Cloud: AWS

## Rules it has to follow

- **PIPEDA** - Canada's privacy law for businesses. It covers how Bayfront collects and protects customer info.
- **OSFI B-13** - this is a guideline for banks on tech and cyber risk. Bayfront isn't a bank, but it partners with a big Canadian bank, and the bank requires Bayfront to meet the same standards.

## How it uses AWS

| AWS service | What it's used for | Data |
|---|---|---|
| EC2 | Servers that run the app | Handles customer data as it comes in |
| RDS | Customer database | Name, address, date of birth, phone, SIN, credit score, income, bank account number |
| S3 | File storage | Driver's licence photos, pay stubs, bank statements |

## Why I set it up this way

I wanted it to be close to the Capital One breach. They also used AWS and stored customer application data in S3, and the regulator said they didn't assess their cloud risks properly. Bayfront holds the same kind of data, so the lessons carry over.
