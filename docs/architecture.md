# System Architecture

## 1. Overview

The Serverless Transaction Risk Detection System is a cloud-based
application designed to analyze simulated financial transactions
using predefined business rules and AWS serverless services.

The application validates transaction data, calculates a risk
score, classifies risk levels and generates actionable recommendations.

## 2. Architecture Diagram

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

    H --> K[JSON Response]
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

## 3. Technology Stack

| Technology | Responsibility |
|---|---|
| AWS Lambda | Serverless computation |
| Amazon CloudWatch | Logging and performance monitoring |
| AWS IAM | Role-based access control |
| Python 3.13 | Transaction processing and business logic |
| JSON | Structured input and output |
| AWS CLI | Function retrieval and cloud interaction |
| Git and GitHub | Version control and documentation |

## 4. Application Components

### Input Validation

- Verifies mandatory transaction fields.
- Validates input data types.
- Rejects negative and zero transaction amounts.
- Validates transaction hours and frequency.
- Generates structured validation errors.

### Risk Detection Engine

The application evaluates six independent business rules.
Each matching condition contributes predefined risk points.

| Risk Factor | Condition | Points |
|---|---|---:|
| High transaction amount | Above INR 50,000 | 25 |
| International transaction | Country mismatch | 20 |
| High transaction frequency | More than 5 in 10 minutes | 20 |
| Unusual transaction time | 00:00 to 04:59 | 10 |
| New device | New device detected | 15 |
| Spending anomaly | Above 3 times previous average | 10 |
| **Maximum Score** | | **100** |

### Risk Classification

| Score | Risk Level | Recommended Action |
|---|---|---|
| 0-29 | LOW | APPROVE |
| 30-59 | MEDIUM | ADDITIONAL_VERIFICATION |
| 60-100 | HIGH | FLAG_FOR_REVIEW |

## 5. Security and Access Management

AWS IAM provides an execution role that allows Lambda
to write application logs to Amazon CloudWatch.

| Permission | Purpose |
|---|---|
| logs:CreateLogGroup | Create log groups |
| logs:CreateLogStream | Create log streams |
| logs:PutLogEvents | Publish execution logs |

Security practices implemented:

- IAM execution role for CloudWatch logging.
- No hardcoded AWS credentials.
- No customer identifiers in application logs.
- Input validation and exception handling.
- Simulated transaction data only.

## 6. Logging and Monitoring

Amazon CloudWatch provides visibility into application
execution and transaction processing.

| Log Level | Purpose |
|---|---|
| INFO | Successfully processed transactions |
| WARNING | Invalid or incomplete transactions |
| ERROR | Unexpected processing failures |

Monitored metrics include:

- Invocation count
- Execution duration
- Error count
- Success rate
- Throttles
- Concurrent executions

## 7. Deployment Configuration

| Configuration | Value |
|---|---|
| Function Name | TransactionRiskDetection |
| AWS Region | us-east-1 |
| Runtime | Python 3.13 |
| Memory | 128 MB |
| Invocation Type | Synchronous |
| External Dependencies | None |
| Architecture Pattern | Serverless |

## 8. Design Advantages

- No server provisioning or maintenance.
- Lightweight Python implementation.
- Explainable risk scoring methodology.
- Centralized application monitoring.
- Independent business rules.
- Structured and consistent responses.

## 9. Limitations

- Uses predefined educational risk thresholds.
- Relies on simulated transaction data.
- Transaction history and device status are supplied as inputs.
- Does not execute or block actual financial transactions.
- Fraud detection accuracy has not been evaluated against
  a labeled financial dataset.

## 10. Future Enhancements

- Amazon DynamoDB for transaction history.
- Amazon API Gateway for REST API integration.
- Amazon SNS for high-risk transaction alerts.
- Machine learning-based anomaly detection.
- Automated deployment using CI/CD pipelines.
- Real-time transaction velocity calculation.
