from datetime import datetime
class ValidationError(Exception):
    """Custom exception raised when user input is invalid."""
def validate_amount(raw_value: str) -> float:
    try:
        amount = float(raw_value.strip())
    except ValueError as exc:
        raise ValidationError("Amount must be a valid number.") from exc

    if amount <= 0:
        raise ValidationError("Amount must be greater than zero.")
    return round(amount, 2)
def validate_date(raw_date: str) -> str:
    cleaned = raw_date.strip()
    if not cleaned:
        return datetime.today().strftime("%Y-%m-%d")
    try:
        parsed = datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValidationError("Date must be in YYYY-MM-DD format.") from exc
    return parsed.strftime("%Y-%m-%d")
def validate_non_empty(raw_text: str, field_name: str) -> str:
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValidationError(f"{field_name} cannot be empty.")
    return cleaned