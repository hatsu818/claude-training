import re


def validate_email(email: str) -> bool:
    """メールアドレスの形式を検証する"""
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    """日本の電話番号形式を検証する（例: 090-1234-5678 または 0312345678）"""
    pattern = r'^(0\d{1,4}-?\d{1,4}-?\d{4})$'
    return bool(re.match(pattern, phone))
