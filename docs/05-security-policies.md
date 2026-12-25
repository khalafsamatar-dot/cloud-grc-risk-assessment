# Security Policies

These are three short policies Bayfront would need to put the controls from the [risk register](04-risk-register-v2.md) in place. Each one is tied to the risks it covers. Real policies would be longer and go through legal review, but these cover the main rules.

**Owner:** Risk & Compliance · **Approved by:** CEO · **Review:** every 12 months, or after any major incident

---

## 1. Access Control Policy

**Covers risks:** R1, R2, R4 · **NIST CSF:** PR.AA

**Purpose.** Make sure people and systems only have the access they need to do their job.

**Applies to:** all employees, contractors and system accounts (including AWS IAM roles).

**Rules**
1. **Least privilege.** Access is based on job role. Nobody gets access "just in case."
2. **MFA everywhere.** MFA is required for email, the VPN, the AWS console and any system with customer data.
3. **Sensitive data is masked.** Customer Support sees only the last 3 digits of a SIN. Full SINs are limited to roles that need them for credit checks.
4. **Privileged access is limited.** Admin access to AWS is limited to named people in IT, approved by the IT manager, and reviewed every quarter.
5. **System accounts follow the same rules.** Each AWS IAM role only gets the permissions its job needs. For example, the web server role cannot read customer files in S3.
6. **Access reviews.** Managers confirm their team's access every quarter. Anything not needed is removed.
7. **Leavers.** Access is removed on someone's last day.

---

## 2. Incident Response Policy

**Covers risks:** R5 (and any breach) · **NIST CSF:** DE, RS, RC

**Purpose.** Make sure Bayfront finds, contains and recovers from security incidents quickly, and meets its legal duties.

**Rules**
1. **Report it.** Any employee who suspects an incident reports it to the security on-call right away. No one gets in trouble for reporting a false alarm.
2. **Triage within 1 hour.** The on-call decides if it is a real incident and how serious it is (Low, Medium, High).
3. **Contain first.** Cut off the attacker's access (revoke keys, disable accounts, isolate servers) before anything else.
4. **Preserve evidence.** Do not delete logs or wipe affected systems until the investigation is done.
5. **Investigate.** Use CloudTrail and other logs to find out how they got in, what they accessed and for how long.
6. **Notify under PIPEDA.** If personal information was involved and there is a real risk of significant harm, Bayfront reports it to the Privacy Commissioner of Canada, notifies affected customers, and keeps a record of the breach. The partner bank is also notified as required by the partnership agreement.
7. **Recover and learn.** Restore normal operations, then hold a lessons-learned review within 2 weeks and update the risk register.

**The process is mapped step by step in the [business requirements doc](07-business-requirements.md).**

---

## 3. Third-Party (Vendor) Risk Policy

**Covers risk:** R3 · **NIST CSF:** GV.SC

**Purpose.** Manage the risk of sharing customer data with outside companies. Under PIPEDA, Bayfront is still accountable for data it sends to a vendor.

**Rules**
1. **Assess before sharing.** Any vendor that will receive customer data is reviewed before the contract is signed. This includes a security questionnaire and their latest SOC 2 report, if they have one.
2. **Share the minimum.** Only send the data the vendor actually needs.
3. **Contract terms.** Contracts must include breach notification within 72 hours, the right to audit, and data deletion when the contract ends.
4. **Review every year.** High-risk vendors (credit bureau, partner bank) are reviewed every year.
5. **Vendor list.** Risk & Compliance keeps a list of every vendor, what data they receive, and their risk rating.
