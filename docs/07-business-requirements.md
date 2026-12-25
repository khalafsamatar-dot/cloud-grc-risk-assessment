# Business Requirements - Security Monitoring and Incident Response

This is the business analysis (BA) side of the project. The top risk on the register is R5: Bayfront has no way to see attacks happening. Before IT picks any tools, a BA would document who is affected, what the business needs, and how the process should work. That's what this doc does.

## 1. Problem statement

Bayfront Ledger stores government ID, pay stubs, SINs and bank details for 250,000 customers in AWS, but has no monitoring or alerts on that data. If someone downloads customer files, nobody would know. Capital One had a similar gap and only found out about its 2019 breach from an outside tip. Bayfront needs to detect and respond to suspicious activity within minutes, not months, and meet its PIPEDA breach reporting duties.

## 2. Stakeholders

| Stakeholder | What they care about | Role in this project |
|---|---|---|
| CEO / Leadership | Avoiding fines, lawsuits and losing the bank partnership | Approves budget and policy (Accountable) |
| IT / Cloud Security | Tools that catch real threats without too many false alarms | Builds and runs monitoring (Responsible) |
| Risk & Compliance | Meeting PIPEDA and the partner bank's OSFI B-13 expectations | Owns the incident response policy (Responsible) |
| Customer Support | Knowing what to tell customers if there's a breach | Handles customer questions (Consulted) |
| Partner bank | Being told quickly about any incident | Receives notification (Informed) |
| Customers | Their personal information being protected | Notified if affected (Informed) |

## 3. Current state vs future state

| | Current state | Future state |
|---|---|---|
| Visibility | No logs on who accesses customer files | Every access to S3 and the database is logged |
| Detection | Breaches found by accident or outside tip | Automated alerts on unusual activity within 15 minutes |
| Response | No documented process | Clear steps: triage, contain, investigate, notify, recover |
| Reporting | No way to know what was taken | Logs show exactly what was accessed, for PIPEDA reports |

## 4. Business requirements

| ID | Requirement | Priority |
|---|---|---|
| BR-1 | Bayfront must be able to see who accessed customer data, when, and what they accessed | Must have |
| BR-2 | Suspicious activity must be flagged to the security team within 15 minutes | Must have |
| BR-3 | Bayfront must be able to contain an incident within 1 hour of confirming it | Must have |
| BR-4 | Bayfront must meet PIPEDA breach reporting and record-keeping requirements | Must have |
| BR-5 | Leadership must get a monthly summary of security alerts and incidents | Should have |
| BR-6 | Logs must be kept for at least 1 year for investigations and audits | Should have |

## 5. Functional requirements

| ID | The system must... | Traces to |
|---|---|---|
| FR-1 | Log every read, write and delete on S3 buckets with customer data | BR-1, BR-6 |
| FR-2 | Log every login and permission change in AWS | BR-1 |
| FR-3 | Alert when one user or role downloads more than 100 customer files in an hour | BR-2 |
| FR-4 | Alert on logins from new countries or impossible travel | BR-2 |
| FR-5 | Send alerts to the on-call security person by email and phone | BR-2 |
| FR-6 | Allow the on-call to disable a user or revoke a role's keys in one step | BR-3 |
| FR-7 | Store logs in a separate account that attackers can't delete | BR-4, BR-6 |
| FR-8 | Produce a monthly report of alerts by type and severity | BR-5 |
| FR-9 | Log who reads or changes customer records in the RDS database | BR-1, BR-6 |

## 6. User stories

**US-1.** As a **security analyst**, I want to get an alert when someone downloads an unusual number of customer files, so that I can stop a breach while it's happening.
- *Acceptance criteria:* Given a role downloads more than 100 files from the customer bucket within an hour, when the threshold is crossed, then an alert reaches the on-call within 15 minutes and includes the role name, file count and source IP.

**US-2.** As a **compliance officer**, I want a record of exactly what data was accessed in an incident, so that I can decide if we have to report it under PIPEDA.
- *Acceptance criteria:* Given an incident, when I search the logs by date and role, then I can see every file accessed and export the list.

**US-3.** As the **CEO**, I want a monthly one-page summary of security incidents, so that I know if our risk is going up or down without reading technical logs.
- *Acceptance criteria:* The report shows the number of alerts, confirmed incidents and average time to detect, compared to the previous month.

## 7. Future-state process: incident response

```mermaid
flowchart TD
    A[Alert fires or employee reports something] --> B{Real incident?}
    B -- No --> C[Close alert and tune the rule]
    B -- Yes --> D[Rate severity: Low / Medium / High]
    D --> E[Contain: revoke keys, disable accounts, isolate servers]
    E --> F[Investigate with CloudTrail and database audit logs]
    F --> G{Personal info involved and real risk of significant harm?}
    G -- Yes --> H[Report to Privacy Commissioner, notify customers and partner bank]
    G -- No --> I[Record the incident internally]
    H --> J[Recover and restore normal operations]
    I --> J
    J --> K[Lessons learned within 2 weeks and update risk register]
```

## 8. Success metrics

| Metric | Today | Target |
|---|---|---|
| Time to detect suspicious data access | Unknown (no monitoring) | Under 15 minutes |
| Time to contain a confirmed incident | No process | Under 1 hour |
| Customer data access that is logged | 0% | 100% |

## 9. Assumptions and constraints

- Bayfront stays on AWS, so AWS-native tools (CloudTrail, GuardDuty) are preferred over buying a separate product.
- CloudTrail covers AWS account activity and S3 files, but not queries inside the database. RDS needs its own audit logging turned on (FR-9).
- GuardDuty's detections are built in, so the 100 files per hour alert (FR-3) needs a separate CloudWatch alarm on the CloudTrail logs.
- IT has 2-3 people available for setup, so the solution has to be mostly configuration, not custom code.
- Alert thresholds (like 100 files per hour) are starting points and will be tuned after the first month to cut false alarms.
