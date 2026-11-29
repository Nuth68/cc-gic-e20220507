# Cloud Lab 8 Submission — Cost Estimation

- **Student name:** Prave Vinuth
- **Student ID:** e20220507
- **Date completed:** 29 November 2026
- **Public estimate link:** [AWS Pricing Calculator estimate](https://calculator.aws/#/estimate?id=8f88f5bcc26853d9728e05c0bf3a4122cb3f33be)
- **CSV export:** [My Estimate.csv](My%20Estimate.csv)

The estimate uses the **US West (Oregon)** region and includes an Application Load Balancer, Amazon EC2, and Amazon RDS for MySQL.

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | $51.47 | $617.64 |
| Amazon EC2 | $32.19 | $386.31 |
| Amazon RDS for MySQL | $285.07 | $3,420.84 |
| **Total** | **$368.73** | **$4,424.76** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. **Amazon RDS for MySQL** costs the most at **$285.07 per month**. The estimate uses a `db.m6g.large` instance with 100 GB of gp2 storage and a **Multi-AZ** deployment, which provisions a standby in another Availability Zone for higher availability.

2. Changing the deployment to **Single-AZ** reduces the RDS estimate by about half, from **$285.07** to approximately **$142.54 per month** (about **$1,710.42 for 12 months**). This is an approximate comparison based on the calculator's Multi-AZ total; the saved shared estimate remains Multi-AZ. Single-AZ removes the standby in a second Availability Zone, so you lose automatic failover and the additional availability and resilience it provides.

3. The EC2 workload runs one `t4g.small` instance at baseline and scales to two only for the configured weekday peak of 8 hours 30 minutes. That uses fewer instance-hours than paying for two instances around the clock, so the estimate is cheaper than a constant two-instance workload.

4. Estimating first gives a budget expectation before resources are deployed. It helps compare design choices, spot expensive components, and adjust capacity or availability to fit cost and reliability needs before real usage creates charges.

## AI note (optional)

<!-- Add one suggestion from an AI tool and how you checked it, if applicable. -->
