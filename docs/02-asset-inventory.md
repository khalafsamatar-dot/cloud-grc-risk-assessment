# Asset Inventory

This is the list of what Bayfront needs to protect. You can't protect something if you don't know you have it, so this comes first (NIST "Identify").

| # | Asset | What data it has or touches | Sensitivity | Owner |
|---|---|---|---|---|
| 1 | RDS database | Customer records - name, address, DOB, SIN, credit score, income, bank account | High | IT |
| 2 | S3 storage | Uploaded files - licence/ID photos, pay stubs, bank statements | High | IT |
| 3 | EC2 servers | All customer data passes through here | High | IT |
| 4 | Mobile app | Customer info, uploaded documents, logins | High | Software Development |
| 5 | Employee laptops | Can access customer systems and data | High | IT (employees use them) |
| 6 | Credit bureau | We send name, DOB, address, SIN and get back credit scores | High | Risk & Compliance |
| 7 | Partner bank | Funds the loans, gets customer and loan data | High | Risk & Compliance |
| 8 | IAM roles | Control who can access everything above | High | IT |

## Notes

- Everything ended up High. That makes sense for a lender holding SINs and bank info, but it means I need the risk register to figure out what to deal with first.
- IAM roles are basically the keys to everything. Too many permissions on an IAM role was a big part of the Capital One breach, so only a few people should have these.
- Employees can see more than they need to. A support agent shouldn't be able to pull up every customer's SIN. I flagged this for the risk register.
- When we send data to the credit bureau or the bank, it leaves our hands, so we need to manage those vendors too.
