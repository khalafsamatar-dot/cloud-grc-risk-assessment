# Risk Register (v1)

These are the main risks I found for Bayfront. This version only has the scores before any controls (inherent risk). I'm adding controls and new scores in the next version.

## How I scored them

Score = Likelihood x Impact (out of 25)

- Likelihood: 1 rare, 2 unlikely, 3 possible, 4 likely, 5 almost certain
- Impact: 1 minor, 2 small, 3 moderate, 4 major, 5 severe
- 15-25 = High, 8-14 = Medium, 1-7 = Low

## Risks

| ID | Risk | L | I | Score | Rating |
|---|---|---|---|---|---|
| R5 | No monitoring or alerts on S3 or the database, so a breach goes unnoticed for a long time | 5 | 5 | 25 | High |
| R1 | A misconfigured EC2 server lets a hacker steal IAM keys and download customer files from S3 | 4 | 5 | 20 | High |
| R2 | An employee clicks a phishing email and the hacker gets into their laptop | 5 | 4 | 20 | High |
| R4 | An employee misuses their access to look up or sell customer SINs and bank info | 3 | 4 | 12 | Medium |
| R3 | The credit bureau gets hacked and our customers' info leaks | 2 | 4 | 8 | Medium |

## Why I rated them this way

**R5 - No monitoring (25):** With no alerts set up, any breach is pretty much guaranteed to go unnoticed, and the longer it goes the more data gets taken. Capital One only found out because someone outside the company tipped them off.

**R1 - Cloud misconfiguration (20):** This is basically the Capital One attack. Cloud misconfigurations happen a lot, and Bayfront's IAM role has more access than it needs. S3 has ID photos, pay stubs and bank statements for 250,000 people.

**R2 - Phishing (20):** With 150 employees getting emails every day, someone is going to click eventually. I gave it a 4 for impact instead of 5 because the hacker only gets one person's access and it's slower than grabbing everything at once, but that person can still see all customer records.

**R4 - Insider misuse (12):** Most employees are honest, but it only takes one. The impact is high because right now support staff can see any customer's record.

**R3 - Credit bureau breach (8):** Credit bureaus have strong security but it has happened before (Equifax in 2017). Even though it wouldn't be our breach, under PIPEDA we're still responsible for data we share, and customers would blame us.

## What stood out

1. Not being able to see attacks is the biggest issue, and it makes every other risk worse.
2. Too much access is behind 3 of the 5 risks. Limiting access to only what people need (least privilege) is the first thing I'd fix.
3. Sharing data with a partner doesn't make it their problem. Bayfront is still on the hook.
