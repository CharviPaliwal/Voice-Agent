def normalize_phone(phone: str) -> str:
    phone = phone.strip().replace(" ", "").replace("-", "")

    # Already in E.164 format
    if phone.startswith("+"):
        return phone

    # Indian number with country code but missing '+'
    if phone.startswith("91") and len(phone) == 12:
        return f"+{phone}"

    # 10-digit Indian mobile number
    if len(phone) == 10:
        return f"+91{phone}"

    raise ValueError("Invalid phone number format.")