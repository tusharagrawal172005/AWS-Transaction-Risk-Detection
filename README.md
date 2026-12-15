# Serverless Transaction Risk Detection System

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=for-the-badge)
![CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=for-the-badge)
![Architecture](https://img.shields.io/badge/Architecture-Serverless-2563EB?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)

A serverless transaction risk detection application built using AWS Lambda,
Python, Amazon CloudWatch and AWS IAM. The system analyzes simulated
financial transactions using six predefined business rules, calculates
risk scores and generates explainable risk classifications.

---

## Project Highlights

| Metric | Result |
|---|---|
| Risk Detection Rules | 6 |
| Risk Score Range | 0–100 |
| Risk Categories | LOW, MEDIUM, HIGH |
| AWS Test Cases Passed | 7/7 |
| Observed Lambda Invocations | 13 |
| Observed Average Execution Time | 13.25 ms |
| Observed Execution Errors | 0 |
| External Python Dependencies | None |

---

## Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Risk Scoring Methodology](#risk-scoring-methodology)
- [Sample Transaction](#sample-transaction)
- [Project Structure](#project-structure)
- [Installation and Deployment](#installation-and-deployment)
- [Testing and Validation](#testing-and-validation)
- [Performance Monitoring](#performance-monitoring)
- [Project Screenshots](#project-screenshots)
- [Security Practices](#security-practices)
- [Future Enhancements](#future-enhancements)

---

## Project Overview

This project demonstrates how serverless cloud computing can support
transaction risk analysis without managing dedicated servers.

The application accepts transaction details in JSON format, validates
the input and evaluates multiple risk indicators. Each matching condition
contributes a predefined number of risk points.

Based on the cumulative score, the system recommends transaction approval,
additional verification or manual review.

The implementation uses simulated financial data and is designed as
an educational cloud computing prototype.

## Problem Statement

Financial transactions may exhibit unusual patterns such as:

- Transactions involving unusually large amounts.
- Unexpected international transactions.
- Multiple transactions within a short period.
- Transactions during unusual hours.
- Transactions originating from new devices.
- Significant deviations from historical spending patterns.

The objective is to develop a lightweight and explainable risk detection
system that identifies these indicators and provides structured
recommendations using AWS serverless infrastructure.

---

## Key Features

- Serverless transaction processing using AWS Lambda.
- Six independent risk detection rules.
- Weighted risk scoring from 0 to 100.
- Automated risk classification.
- Transaction velocity checks.
- Spending pattern analysis.
- Mandatory field and data type validation.
- Exception handling and structured error responses.
- Centralized logging through Amazon CloudWatch.
- IAM-based access management.
- JSON-based input and output.
- No third-party Python dependencies.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| AWS Lambda | Serverless computation |
| Python 3.13 | Backend development and business logic |
| Amazon CloudWatch | Logging and performance monitoring |
| AWS IAM | Access control and execution permissions |
| AWS CLI | Remote function retrieval |
| JSON | Structured data exchange |
| Git | Version control |
| GitHub | Source code management and documentation |
| VS Code | Development environment |

---

## System Architecture

```mermaid
flowchart TD
    A[Transaction Input - JSON] --> B[AWS Lambda]
    B --> C{Input Validation}

    C -->|Invalid| D[Validation Error]
    C -->|Valid| E[Risk Detection Engine]

    E --> F[Risk Score Calculation]
    F --> G{Risk Classification}

    G -->|0-29| H[LOW - Approve]
    G -->|30-59| I[MEDIUM - Additional Verification]
    G -->|60-100| J[HIGH - Flag for Review]

    H --> K[Structured JSON Response]
    I --> K
    J --> K
    D --> K

    B --> L[Amazon CloudWatch Logs]
    M[AWS IAM Execution Role] -. Permissions .-> B

    style A fill:#2563EB,color:#FFFFFF
    style B fill:#FF9900,color:#000000
    style C fill:#7C3AED,color:#FFFFFF
    style D fill:#DC2626,color:#FFFFFF
    style E fill:#2563EB,color:#FFFFFF
    style F fill:#2563EB,color:#FFFFFF
    style G fill:#7C3AED,color:#FFFFFF
    style H fill:#16A34A,color:#FFFFFF
    style I fill:#F59E0B,color:#000000
    style J fill:#DC2626,color:#FFFFFF
    style K fill:#0891B2,color:#FFFFFF
    style L fill:#DB2777,color:#FFFFFF
    style M fill:#475569,color:#FFFFFF
```

### Application Workflow

1. Receive simulated transaction details through a JSON event.
2. Validate mandatory fields, data types and numerical ranges.
3. Evaluate six independent risk detection rules.
4. Calculate the cumulative risk score.
5. Determine the risk category.
6. Generate a recommended action and supporting reasons.
7. Record processing information in Amazon CloudWatch.

[View Detailed Architecture Documentation](docs/architecture.md)

---

## Risk Scoring Methodology

The system uses a weighted rule-based scoring model.

Each satisfied condition adds a predefined number of points
to the overall risk score.

| Risk Indicator | Detection Condition | Risk Points |
|---|---|---:|
| High Transaction Amount | Amount above ₹50,000 | 25 |
| International Transaction | Transaction country differs from home country | 20 |
| High Transaction Frequency | More than 5 transactions in 10 minutes | 20 |
| Unusual Transaction Time | Between 00:00 and 04:59 | 10 |
| New Device | Transaction initiated from a new device | 15 |
| Spending Anomaly | Amount exceeds 3 times the previous average | 10 |
| **Maximum Risk Score** | | **100** |

### Risk Classification

| Risk Score | Risk Level | Recommended Action |
|---|---|---|
| 0–29 | 🟢 LOW | APPROVE |
| 30–59 | 🟡 MEDIUM | ADDITIONAL_VERIFICATION |
| 60–100 | 🔴 HIGH | FLAG_FOR_REVIEW |

### Example Calculation

Consider a customer making a transaction of ₹65,000 with
a previous average transaction amount of ₹15,000.

| Matched Condition | Points |
|---|---:|
| Amount exceeds ₹50,000 | 25 |
| Amount exceeds 3 × ₹15,000 | 10 |
| **Total Risk Score** | **35** |

The transaction is classified as MEDIUM risk and requires
additional verification.

---

## Sample Transaction

### Input JSON

```json
{
  "transaction_id": "TXN1003",
  "customer_id": "CUST103",
  "amount": 85000,
  "transaction_country": "USA",
  "home_country": "India",
  "transaction_hour": 2,
  "transactions_last_10_minutes": 7,
  "new_device": true,
  "average_transaction_amount": 15000
}
```

### Output JSON

```json
{
  "transaction_id": "TXN1003",
  "risk_score": 100,
  "risk_level": "HIGH",
  "recommended_action": "FLAG_FOR_REVIEW",
  "risk_factors": [
    "High transaction amount",
    "International transaction",
    "High transaction frequency",
    "Unusual transaction time",
    "New device detected",
    "Amount exceeds spending average"
  ]
}
```

All six risk indicators are triggered, resulting in the
maximum risk score of 100.

---

## Project Structure

| File or Directory | Description |
|---|---|
| [lambda_function.py](lambda_function.py) | Core transaction processing logic |
| [test-events](test-events/) | Seven simulated JSON test events |
| [screenshots](screenshots/) | AWS implementation screenshots |
| [Architecture](docs/architecture.md) | System design and architecture |
| [Setup Guide](docs/setup.md) | Installation and deployment instructions |
| [Test Cases](docs/test_cases.md) | Expected and actual test results |
| [.gitignore](.gitignore) | Git exclusion configuration |
| [LICENSE](LICENSE) | MIT License |

---

## Installation and Deployment

### Prerequisites

- AWS account
- Python 3.13
- Git
- AWS CLI v2 (optional)

### Clone the Repository

```bash
git clone https://github.com/tusharagrawal172005/AWS-Transaction-Risk-Detection.git
cd AWS-Transaction-Risk-Detection
```

### AWS Lambda Configuration

| Configuration | Value |
|---|---|
| Function Name | TransactionRiskDetection |
| Runtime | Python 3.13 |
| Region | us-east-1 |
| Memory | 128 MB |
| Handler | lambda_function.lambda_handler |
| Invocation Type | Synchronous |

### Deployment Steps

1. Create an AWS Lambda event function.
2. Select the Python 3.13 runtime.
3. Configure the basic Lambda execution role.
4. Copy the source code into lambda_function.py.
5. Deploy the function.
6. Execute the provided JSON test events.
7. Verify application logs and performance metrics.

### Local Execution

Run the following command from the repository root.

```bash
python -c "import json, lambda_function as f; print(json.dumps(f.lambda_handler(json.load(open('test-events/high_risk.json')), None), indent=2))"
```

[View Complete Setup and Deployment Guide](docs/setup.md)

---

## Testing and Validation

Seven transaction scenarios were executed using the AWS Lambda
console to verify risk classification and input validation.

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| [Normal Transaction](test-events/low_risk.json) | LOW – 0 | LOW – 0 | ✅ PASS |
| [Medium Risk](test-events/medium_risk.json) | MEDIUM – 35 | MEDIUM – 35 | ✅ PASS |
| [High Risk](test-events/high_risk.json) | HIGH – 100 | HIGH – 100 | ✅ PASS |
| [International](test-events/international.json) | LOW – 20 | LOW – 20 | ✅ PASS |
| [High Frequency](test-events/high_frequency.json) | LOW – 20 | LOW – 20 | ✅ PASS |
| [Invalid Amount](test-events/invalid_input.json) | INVALID_INPUT | INVALID_INPUT | ✅ PASS |
| [Missing Fields](test-events/missing_fields.json) | INVALID_INPUT | INVALID_INPUT | ✅ PASS |

### Test Results

- Total Test Cases: **7**
- Passed: **7**
- Failed: **0**
- Test Pass Rate: **100%**

The test pass rate measures correctness against the defined
test scenarios. Real-world fraud detection accuracy has not
been evaluated.

[View Detailed Test Results](docs/test_cases.md)

---

## Performance Monitoring

Amazon CloudWatch was used to monitor Lambda execution
performance and application behavior.

### Observed AWS CloudWatch Metrics

| Metric | Observed Value |
|---|---:|
| Total Invocations | 13 |
| Average Execution Duration | 13.25 ms |
| Minimum Execution Duration | 1.68 ms |
| Maximum Execution Duration | 40.19 ms |
| Execution Errors | 0 |
| Throttles | 0 |
| Execution Success Rate | 100% |
| Maximum Concurrent Executions | 1 |

These measurements were captured during a limited testing
period, including repeated test executions. They are not
production performance benchmarks.

### Application Logging

The application uses Python's built-in logging module to
record processing results and validation failures.

```text
[INFO] status=processed score=0 level=LOW
[INFO] status=processed score=35 level=MEDIUM
[INFO] status=processed score=100 level=HIGH
[INFO] status=processed score=20 level=LOW
[WARNING] status=rejected reason=Missing fields: customer_id, amount
```

### Log Levels

| Level | Purpose |
|---|---|
| INFO | Successful transaction processing |
| WARNING | Invalid or incomplete transaction data |
| ERROR | Unexpected processing failures |

---

## Project Screenshots

### AWS Lambda Function

![AWS Lambda Function](screenshots/lambda_function.png)

### High-Risk Transaction Execution

![High Risk Transaction](screenshots/test_execution.png)

### Amazon CloudWatch Logs

![CloudWatch Logs](screenshots/cloudwatch_logs.png)

### Lambda Performance Monitoring

![Performance Monitoring](screenshots/monitor.png)

---

## Security Practices

- IAM execution role for CloudWatch logging permissions.
- No hardcoded AWS credentials.
- Input validation before risk calculation.
- Structured exception handling.
- Customer identifiers excluded from application logs.
- No public API endpoint required.
- Simulated financial transaction data.

---

## Design Decisions

### Why AWS Lambda?

- Event-driven execution.
- Automatic infrastructure management.
- On-demand resource allocation.
- Usage-based pricing.
- Native integration with CloudWatch.

### Why Rule-Based Risk Detection?

- Transparent and explainable decisions.
- No training dataset required.
- Lightweight computation.
- Easily configurable business rules.
- Straightforward testing and validation.

### Why Amazon CloudWatch?

- Centralized execution logging.
- Performance monitoring.
- Error investigation.
- Application troubleshooting.

---

## Limitations

- Risk thresholds are illustrative business rules.
- Historical spending averages are supplied through input data.
- Transaction frequency is supplied by the caller.
- No persistent transaction database is implemented.
- No actual financial transactions are authorized or blocked.
- Real-world fraud detection accuracy remains unverified.

---

## Future Enhancements

- [ ] Amazon DynamoDB integration for transaction history.
- [ ] Amazon API Gateway for REST API integration.
- [ ] Amazon SNS notifications for high-risk transactions.
- [ ] Real-time transaction velocity calculation.
- [ ] Machine learning-based anomaly detection.
- [ ] Automated CI/CD deployment.
- [ ] Configurable risk scoring thresholds.
- [ ] Evaluation using labeled transaction datasets.

---

## Skills Demonstrated

- AWS Cloud Computing
- Serverless Architecture
- Python Development
- Business Rule Implementation
- Risk Scoring
- Data Validation
- Exception Handling
- Cloud Monitoring
- Identity and Access Management
- JSON Data Processing
- Software Testing
- Git and GitHub

---

## Author

**Tushar Agrawal**

B.Tech in Data Science  
Shri Ramdeobaba College of Engineering and Management, Nagpur

[GitHub Profile](https://github.com/tusharagrawal172005)

---

## License

This project is distributed under the [MIT License](LICENSE).

---

> **Disclaimer:** This project is an educational prototype developed
> using simulated financial transactions. It is intended to demonstrate
> serverless cloud architecture and rule-based risk analysis. It is
> not intended for production banking or financial decision-making.