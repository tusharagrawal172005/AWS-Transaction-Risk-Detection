# Test Cases and Execution Results

## 1. Testing Overview

The application was tested using seven simulated financial
transaction scenarios through the AWS Lambda console.

Testing covered risk detection, transaction classification,
input validation and exception handling.

## 2. Testing Environment

| Parameter | Configuration |
|---|---|
| Platform | AWS Lambda |
| Runtime | Python 3.13 |
| Region | us-east-1 |
| Memory Allocation | 128 MB |
| Invocation Type | Synchronous |
| Monitoring | Amazon CloudWatch |
| Test Data | Simulated JSON transactions |

## 3. Test Execution Summary

| Test ID | Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC-01 | Normal Transaction | LOW - 0 | LOW - 0 | PASS |
| TC-02 | Medium Risk | MEDIUM - 35 | MEDIUM - 35 | PASS |
| TC-03 | High Risk | HIGH - 100 | HIGH - 100 | PASS |
| TC-04 | International Transaction | LOW - 20 | LOW - 20 | PASS |
| TC-05 | High Frequency | LOW - 20 | LOW - 20 | PASS |
| TC-06 | Negative Amount | INVALID_INPUT | INVALID_INPUT | PASS |
| TC-07 | Missing Fields | INVALID_INPUT | INVALID_INPUT | PASS |

## 4. Testing Statistics

| Metric | Result |
|---|---:|
| Total Test Cases | 7 |
| Passed | 7 |
| Failed | 0 |
| Test Pass Rate | 100% |
| Positive Test Cases | 5 |
| Negative Test Cases | 2 |

## 5. Detailed Test Scenarios

### TC-01 - Normal Transaction

[View Input JSON](../test-events/low_risk.json)

- Transaction Amount: INR 2,000
- Transaction Country: India
- Risk Score: 0
- Risk Level: LOW
- Recommended Action: APPROVE
- Result: PASS

### TC-02 - Medium Risk Transaction

[View Input JSON](../test-events/medium_risk.json)

- Transaction Amount: INR 65,000
- Previous Average: INR 15,000
- High Transaction Amount: +25
- Spending Anomaly: +10
- Risk Score: 35
- Risk Level: MEDIUM
- Recommended Action: ADDITIONAL_VERIFICATION
- Result: PASS

### TC-03 - High Risk Transaction

[View Input JSON](../test-events/high_risk.json)

| Risk Factor | Points |
|---|---:|
| High Transaction Amount | 25 |
| International Transaction | 20 |
| High Transaction Frequency | 20 |
| Unusual Transaction Time | 10 |
| New Device | 15 |
| Spending Anomaly | 10 |
| **Total** | **100** |

- Risk Level: HIGH
- Recommended Action: FLAG_FOR_REVIEW
- Result: PASS

### TC-04 - International Transaction

[View Input JSON](../test-events/international.json)

- Transaction Country: UK
- Home Country: India
- Risk Score: 20
- Risk Level: LOW
- Recommended Action: APPROVE
- Result: PASS

### TC-05 - High Transaction Frequency

[View Input JSON](../test-events/high_frequency.json)

- Transactions in Last 10 Minutes: 12
- Configured Threshold: 5
- Risk Score: 20
- Risk Level: LOW
- Recommended Action: APPROVE
- Result: PASS

### TC-06 - Invalid Transaction Amount

[View Input JSON](../test-events/invalid_input.json)

- Transaction Amount: INR -5,000
- Validation Status: Rejected
- Log Level: WARNING
- Result: PASS

Actual response:

```json
{
  "error": "INVALID_INPUT",
  "message": "amount must be a finite number greater than zero"
}
```

### TC-07 - Missing Mandatory Fields

[View Input JSON](../test-events/missing_fields.json)

- Missing Fields: customer_id, amount
- Validation Status: Rejected
- Log Level: WARNING
- Result: PASS

Actual response:

```json
{
  "error": "INVALID_INPUT",
  "message": "Missing fields: customer_id, amount"
}
```

## 6. Observed Execution Performance

The following execution durations were recorded during
individual AWS Lambda test invocations.

| Test Scenario | Duration | Max Memory Used |
|---|---:|---:|
| Normal Transaction | 33.38 ms | 32 MB |
| Medium Risk | 10.49 ms | 32 MB |
| High Risk | 25.29 ms | 32 MB |
| International Transaction | 1.68 ms | 32 MB |
| High Frequency | 19.67 ms | 32 MB |
| Invalid Amount | 1.87 ms | 32 MB |
| Missing Fields | 7.14 ms | 32 MB |

## 7. Amazon CloudWatch Metrics

Metrics captured during the testing period, including
repeated test executions.

| Metric | Observed Value |
|---|---:|
| Total Invocations | 13 |
| Average Duration | 13.25 ms |
| Minimum Duration | 1.68 ms |
| Maximum Duration | 40.19 ms |
| Execution Errors | 0 |
| Throttles | 0 |
| Execution Success Rate | 100% |
| Maximum Concurrent Executions | 1 |

## 8. Validation and Exception Handling

The application successfully demonstrated:

- Mandatory field validation.
- Negative transaction amount rejection.
- Structured error responses.
- Controlled exception handling.
- Warning-level logging for rejected inputs.
- Risk classification for valid transactions.

## 9. How to Reproduce Tests

1. Open the deployed AWS Lambda function.
2. Navigate to the Test tab.
3. Create a new synchronous test event.
4. Copy a JSON file from the test-events directory.
5. Execute the test.
6. Compare the response with the expected result.
7. Verify the corresponding CloudWatch logs.

## 10. Conclusion

All seven defined test scenarios produced the expected
risk classification or validation response.

The recorded performance metrics represent a limited
testing period using simulated transactions.

The 100% test pass rate measures correctness against
predefined test cases. It does not establish real-world
fraud detection accuracy or production scalability.
