# Setup and Deployment Guide

## 1. Prerequisites

- AWS account with appropriate permissions
- Python 3.13 for local execution
- Git for version control
- AWS CLI v2 (optional)
- Basic understanding of Python and JSON

No external Python libraries are required.

## 2. Clone the Repository

```bash
git clone https://github.com/tusharagrawal172005/AWS-Transaction-Risk-Detection.git
cd AWS-Transaction-Risk-Detection
```

## 3. AWS Account Configuration

1. Sign in to the AWS Management Console.
2. Verify the account plan and available credits.
3. Review AWS Free Tier eligibility.
4. Select the preferred AWS region.

The reference deployment uses US East (N. Virginia).

## 4. Create an AWS Lambda Function

Navigate to AWS Lambda and select Create Event Function.

Choose Author from scratch and configure the following settings.

| Configuration | Value |
|---|---|
| Function Name | TransactionRiskDetection |
| Runtime | Python 3.13 |
| Region | us-east-1 |
| Memory | 128 MB |
| Execution Role | Basic Lambda execution role |
| Handler | lambda_function.lambda_handler |
| Invocation Type | Synchronous |

Keep optional infrastructure features disabled.

## 5. Deploy the Python Code

1. Open the Lambda function.
2. Navigate to the Code tab.
3. Open lambda_function.py.
4. Replace the default code with the repository source code.
5. Click Deploy.
6. Verify the deployment success notification.

[View Source Code](../lambda_function.py)

## 6. IAM Permissions

The Lambda execution role requires the following
permissions for Amazon CloudWatch logging.

| Permission | Purpose |
|---|---|
| logs:CreateLogGroup | Create log groups |
| logs:CreateLogStream | Create log streams |
| logs:PutLogEvents | Publish execution logs |

Follow the principle of least privilege and avoid
hardcoding AWS credentials.

## 7. Execute Test Cases

1. Open the Test tab.
2. Select Create new event.
3. Choose Synchronous invocation.
4. Set event sharing to Private.
5. Enter a descriptive event name.
6. Paste the corresponding JSON input.
7. Click Save and Test.
8. Verify the execution response.

### Available Test Events

| Test Case | Input File |
|---|---|
| Normal Transaction | [JSON](../test-events/low_risk.json) |
| Medium Risk | [JSON](../test-events/medium_risk.json) |
| High Risk | [JSON](../test-events/high_risk.json) |
| International Transaction | [JSON](../test-events/international.json) |
| High Frequency | [JSON](../test-events/high_frequency.json) |
| Invalid Amount | [JSON](../test-events/invalid_input.json) |
| Missing Fields | [JSON](../test-events/missing_fields.json) |

[View Detailed Testing Results](test_cases.md)

## 8. Local Execution

The risk detection logic can also be executed locally
without an AWS connection.

Run the following command from the project root.

```bash
python -c "import json, lambda_function as f; print(json.dumps(f.lambda_handler(json.load(open('test-events/high_risk.json')), None), indent=2))"
```

Expected result:

- Risk Score: 100
- Risk Level: HIGH
- Recommended Action: FLAG_FOR_REVIEW

## 9. Amazon CloudWatch Logging

Navigate to CloudWatch > Logs > Log Management.

Open the following log group:

```text
/aws/lambda/TransactionRiskDetection
```

Select the latest log stream and apply the following filter:

```text
"status="
```

### Example Application Logs

```text
status=processed score=0 level=LOW
status=processed score=35 level=MEDIUM
status=processed score=100 level=HIGH
status=processed score=20 level=LOW
status=rejected reason=Missing fields: customer_id, amount
```

Application logs exclude customer identifiers and
raw transaction payloads.

## 10. Performance Monitoring

Navigate to Lambda > TransactionRiskDetection > Monitor.

Review the following metrics:

- Invocations
- Execution duration
- Error count
- Success rate
- Throttles
- Concurrent executions

Validation failures are handled through structured
JSON error responses.

## 11. Resource Cleanup

After completing the demonstration:

1. Save the source code and required screenshots.
2. Record the dedicated IAM execution role name.
3. Delete the TransactionRiskDetection Lambda function.
4. Delete its associated CloudWatch log group if no longer needed.
5. Remove the dedicated IAM role if unused by other resources.
6. Remove unused project-specific customer-managed policies.
7. Review AWS Billing and Cost Management for remaining usage.

Avoid deleting shared IAM roles or unrelated resources.

## 12. Cost Considerations

The project uses lightweight serverless infrastructure
and a limited number of simulated transactions.

Actual charges depend on AWS account eligibility,
available credits, service usage and applicable pricing.

The implementation requires no dedicated EC2 instance,
database or public API endpoint.

## 13. Official References

- [AWS Lambda](https://docs.aws.amazon.com/lambda/)
- [Amazon CloudWatch](https://docs.aws.amazon.com/cloudwatch/)
- [AWS IAM](https://docs.aws.amazon.com/iam/)
- [AWS Free Tier](https://aws.amazon.com/free/)
- [AWS CLI](https://docs.aws.amazon.com/cli/)