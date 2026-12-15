"""Educational risk scoring for simulated transactions. All amounts are in INR."""
import logging
from decimal import Decimal

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def validate(tx):
    if not isinstance(tx, dict):
        raise ValueError("Expected a JSON object")

    text_fields = ("transaction_id", "customer_id", "transaction_country", "home_country")
    money_fields = ("amount", "average_transaction_amount")
    required = text_fields + money_fields + (
        "transaction_hour", "transactions_last_10_minutes", "new_device"
    )
    missing = [key for key in required if key not in tx]
    if missing:
        raise ValueError("Missing fields: " + ", ".join(missing))

    for key in text_fields:
        if not isinstance(tx[key], str) or not tx[key].strip():
            raise ValueError(f"{key} must be a non-empty string")

    for key in money_fields:
        if type(tx[key]) not in (int, float):
            raise ValueError(f"{key} must be a number")
        value = Decimal(str(tx[key]))
        if not value.is_finite() or value <= 0:
            raise ValueError(f"{key} must be a finite number greater than zero")

    hour = tx["transaction_hour"]
    count = tx["transactions_last_10_minutes"]
    if type(hour) is not int or not 0 <= hour <= 23:
        raise ValueError("transaction_hour must be an integer from 0 to 23")
    if type(count) is not int or count < 0:
        raise ValueError("transactions_last_10_minutes must be a non-negative integer")
    if type(tx["new_device"]) is not bool:
        raise ValueError("new_device must be true or false")


def assess(tx):
    amount = Decimal(str(tx["amount"]))
    average = Decimal(str(tx["average_transaction_amount"]))
    country = tx["transaction_country"].strip().casefold()
    home = tx["home_country"].strip().casefold()

    # Each rule has a condition, points and a reason. Use customer-local time.
    rules = [
        (amount > 50000, 25, "High transaction amount"),
        (country != home, 20, "International transaction"),
        (tx["transactions_last_10_minutes"] > 5, 20, "High transaction frequency"),
        (tx["transaction_hour"] < 5, 10, "Unusual transaction time"),
        (tx["new_device"], 15, "New device detected"),
        (amount > 3 * average, 10, "Amount exceeds spending average"),
    ]
    score = 0
    factors = []
    for matched, points, reason in rules:
        if matched:
            score += points
            factors.append(reason)

    if score >= 60:
        level, action = "HIGH", "FLAG_FOR_REVIEW"
    elif score >= 30:
        level, action = "MEDIUM", "ADDITIONAL_VERIFICATION"
    else:
        level, action = "LOW", "APPROVE"

    return {
        "transaction_id": tx["transaction_id"],
        "risk_score": score,
        "risk_level": level,
        "recommended_action": action,
        "risk_factors": factors,
    }


def lambda_handler(event, context):
    try:
        validate(event)
    except ValueError as error:
        logger.warning("status=rejected reason=%s", error)
        return {"error": "INVALID_INPUT", "message": str(error)}

    try:
        result = assess(event)
        logger.info("status=processed score=%s level=%s",
                    result["risk_score"], result["risk_level"])
        return result
    except Exception as error:
        logger.error("status=failed error_type=%s", type(error).__name__)
        raise RuntimeError("Transaction processing failed") from None

