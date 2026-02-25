def is_password_valid(password: str) -> bool:
    return any(char.isdigit() for char in password)
