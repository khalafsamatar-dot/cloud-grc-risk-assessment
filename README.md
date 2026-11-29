# Cloud GRC Risk Assessment - Bayfront Ledger

This is a personal project where I'm doing a cloud risk assessment for a made-up fintech company called Bayfront Ledger. It's a Toronto lending app that runs on AWS.

I'm a Business Technology Management student at TMU and I'm interested in cloud risk and compliance (GRC). I wanted to practice what a GRC analyst actually does, so I built a fake company and assessed it using NIST CSF 2.0, PIPEDA and OSFI B-13.

Note: Bayfront Ledger isn't a real company.

## Why I picked this

I based a lot of this project on the 2019 Capital One breach. A misconfigured firewall on AWS let a hacker grab access keys and download data on around 106 million people, including about 6 million Canadians. What stood out to me was that the regulator fined Capital One for not doing a proper risk assessment before moving to the cloud. So that's what I'm doing here for Bayfront.

## What's in here so far

1. [Company profile](docs/01-company-profile.md) - who Bayfront is, what data it has and how it uses AWS
2. [Asset inventory](docs/02-asset-inventory.md) - the systems and data that need protecting
3. [Risk register](docs/03-risk-register.md) - the main risks, scored by likelihood x impact

## What I'm working on next

- Adding controls to each risk and re-scoring them (residual risk)
- Writing a few basic security policies
- A Python script that calculates and ranks the risk scores
- A Python tool that scans an AWS account for common misconfigurations

## What I found so far

- The biggest problem is that Bayfront has no monitoring. If someone broke in, nobody would notice, which is what happened to Capital One.
- People and systems have way more access than they need. This shows up in 3 of the 5 risks.
- Even if a partner like a credit bureau gets hacked, Bayfront is still responsible under PIPEDA.

## Built by

Khalaf Samatar - BTM student at Toronto Metropolitan University
