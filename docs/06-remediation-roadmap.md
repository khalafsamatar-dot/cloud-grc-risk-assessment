# Remediation Roadmap

This is the plan for putting the controls from the [risk register](04-risk-register-v2.md) in place over 90 days. The order is based on risk score: the highest risks get fixed first.

## Timeline

```mermaid
gantt
    title Bayfront Ledger - 90-day remediation plan
    dateFormat  YYYY-MM-DD
    axisFormat  %b %d
    section Days 0-30
    R5 CloudTrail + GuardDuty + alerts      :a1, 2027-01-04, 14d
    R1 Least-privilege IAM + IMDSv2         :a2, 2027-01-04, 21d
    R1 S3 Block Public Access + KMS         :a3, after a2, 9d
    section Days 31-60
    R2 MFA for all staff                    :b1, 2027-02-03, 14d
    R2 Phishing training + simulations      :b2, 2027-02-03, 28d
    R4 Masked SINs + role-based access      :b3, 2027-02-10, 21d
    section Days 61-90
    R3 Credit bureau vendor assessment      :c1, 2027-03-05, 21d
    R3 Contract updates + data minimization :c2, after c1, 7d
    Quarterly access review + risk update   :c3, 2027-03-26, 7d
```

## Phase details

| Phase | Risk | What gets done | Owner | Effort | Done when |
|---|---|---|---|---|---|
| Days 0-30 | R5 | Turn on CloudTrail in all regions with S3 data events, turn on database audit logging for RDS, turn on GuardDuty, send alerts to on-call | IT / Cloud Security | Low | A test download of 100+ files triggers an alert within 15 minutes |
| Days 0-30 | R1 | Cut every IAM role down to only what it needs, enforce IMDSv2 on all EC2 servers | IT / Cloud Security | Medium | The web server role cannot read the customer files bucket |
| Days 0-30 | R1 | Turn on S3 Block Public Access, encrypt buckets with KMS keys limited to approved roles | IT / Cloud Security | Low | No bucket is public; only approved roles can decrypt |
| Days 31-60 | R2 | Roll out phishing-resistant MFA to all 150 staff | IT | Medium | 100% of accounts have MFA |
| Days 31-60 | R2 | Security training for all staff plus a monthly phishing test | HR + IT | Low | Phishing test click rate under 10% |
| Days 31-60 | R4 | Mask SINs for Customer Support, set up role-based access, turn on access logging | IT + Risk & Compliance | Medium | Support staff see only the last 3 digits |
| Days 61-90 | R3 | Review the credit bureau's SOC 2 report and security questionnaire | Risk & Compliance | Low | Assessment on file and risk-rated |
| Days 61-90 | R3 | Add 72-hour breach notice to contracts, stop sending SIN where it isn't needed | Risk & Compliance + Legal | Low | Contract signed and data fields reduced |
| Day 90 | All | First quarterly access review and risk register update | Risk & Compliance | Low | Register v3 published |

## Why this order

- **R5 first.** Without monitoring, Bayfront can't see if any of the other risks are happening. It's also the cheapest fix: CloudTrail, GuardDuty and database audit logging are mostly settings you turn on.
- **R1 at the same time.** It's the exact attack that hit Capital One, and the fixes are configuration changes, not new tools.
- **R2 and R4 next.** These need people to change how they work (MFA, training, new access levels), so they take longer.
- **R3 last.** It's the lowest score, and contract changes depend on the vendor's timeline.

## How we'll know it worked (KPIs)

| KPI | Target |
|---|---|
| Mean time to detect a suspicious S3 download | Under 15 minutes |
| IAM roles with unused permissions | 0 |
| Staff with MFA turned on | 100% |
| Phishing simulation click rate | Under 10% |
| High-risk vendors with a current assessment | 100% |
| High risks on the register | 0 |
