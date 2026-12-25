# System Architecture and Data Flow

This is the systems analysis (SA) side of the project. It maps how Bayfront's systems connect, where customer data goes, and where the security gaps are. A risk assessment is only as good as your understanding of the system, so this ties the [asset inventory](02-asset-inventory.md) to the [risk register](04-risk-register-v2.md).

## Current architecture (with gaps)

```mermaid
flowchart LR
    C[Customer mobile app] -->|HTTPS| W[Web application firewall]
    W --> E[EC2 app servers]
    E -->|IAM role| S3[(S3 - ID photos, pay stubs, bank statements)]
    E -->|IAM role| R[(RDS - customer records, SIN, bank account)]
    E -->|API| CB[Credit bureau]
    E -->|API| PB[Partner bank]
    L[Employee laptops] -->|VPN| E
    L --> R
    E -.->|metadata service| M[EC2 metadata - temporary keys]

    classDef gap fill:#fde2e2,stroke:#c0392b,color:#000;
    class M,S3,L gap;
```

*Red boxes are where the main gaps are: the metadata service can hand out keys (R1), S3 has no monitoring (R5), and laptops can reach all customer data (R2, R4).*

## Target architecture (after the roadmap)

```mermaid
flowchart LR
    C[Customer mobile app] -->|HTTPS| W[Web application firewall]
    W --> E[EC2 app servers - IMDSv2 only]
    E -->|least-privilege role| S3[(S3 - encrypted with KMS, no public access)]
    E -->|least-privilege role| R[(RDS - SIN masked for support)]
    E -->|minimum data| CB[Credit bureau]
    E -->|API| PB[Partner bank]
    L[Employee laptops - MFA] -->|VPN| E
    S3 --> CT[CloudTrail logs]
    R --> DB[Database audit logs]
    E --> CT
    CT --> GD[GuardDuty]
    GD -->|alert| ON[On-call security]
    CT --> CW[CloudWatch alarms]
    DB --> CW
    CW -->|alert| ON
    CT --> LA[(Separate log archive account)]
    DB --> LA

    classDef fix fill:#e2f5e4,stroke:#27ae60,color:#000;
    class CT,DB,CW,GD,ON,LA fix;
```

*Green boxes are the new monitoring pieces from R5. The labels on other boxes show the R1, R2 and R4 fixes. CloudTrail covers S3 and AWS account activity, and the database audit logs cover who looked at customer records in RDS.*

## Data flow

| # | Data | From | To | Protection today | Gap | Risk |
|---|---|---|---|---|---|---|
| 1 | Login details | Mobile app | EC2 | HTTPS | No MFA for customers yet | - |
| 2 | Loan application (name, SIN, income) | Mobile app | EC2 -> RDS | HTTPS, encrypted at rest | Support staff can see full SINs | R4 |
| 3 | ID photos, pay stubs, bank statements | Mobile app | EC2 -> S3 | Encrypted at rest | No access logging, role has too many permissions | R1, R5 |
| 4 | Name, DOB, address, SIN | EC2 | Credit bureau | HTTPS | Sends SIN even when not required | R3 |
| 5 | Credit score and history | Credit bureau | EC2 -> RDS | HTTPS | - | - |
| 6 | Loan and customer data | EC2 | Partner bank | HTTPS | - | - |
| 7 | Customer records | RDS | Employee laptops | VPN | No MFA, no masking, no database audit logs | R2, R4, R5 |

## Trust boundaries

A trust boundary is anywhere data crosses from one level of control to another. These are the points to watch most closely:

1. **Internet to Bayfront** (mobile app to WAF). Anyone can send requests here, which is why the WAF and EC2 configuration matter so much (R1).
2. **Bayfront to vendors** (EC2 to credit bureau and partner bank). Once data leaves, Bayfront can't control how it's protected, only what it sends (R3).
3. **Employees to customer data** (laptops to RDS). A stolen or misused employee account crosses this boundary (R2, R4).
4. **App servers to storage** (EC2 to S3 and RDS). This is where IAM roles decide what can be read. In the Capital One breach, this is the boundary that failed (R1).
