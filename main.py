import math
import secrets
import string


def check_password_strength(password: str) -> tuple[str, list[str]]:
    feedback: list[str] = []
    score = 0

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score += sum([has_lower, has_upper, has_digit, has_symbol])

    if not has_lower:
        feedback.append("Add lowercase letters.")
    if not has_upper:
        feedback.append("Add uppercase letters.")
    if not has_digit:
        feedback.append("Add digits.")
    if not has_symbol:
        feedback.append("Add special symbols.")

    charset_size = (
        (26 if has_lower else 0)
        + (26 if has_upper else 0)
        + (10 if has_digit else 0)
        + (len(string.punctuation) if has_symbol else 0)
    )
    entropy = len(password) * math.log2(charset_size) if charset_size > 0 else 0.0

    if score >= 6 and entropy >= 60:
        rating = "Strong"
    elif score >= 4:
        rating = "Medium"
    else:
        rating = "Weak"

    feedback.append(f"Estimated entropy: {entropy:.1f} bits.")
    return rating, feedback


def generate_password(length: int = 16) -> str:
    if length < 8:
        length = 8

    alphabet = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in string.punctuation for c in password)
        ):
            return password


def main() -> None:
    print("=== Password Security Tool ===")
    print("1) Check password strength")
    print("2) Generate strong password")
    choice = input("Choose an option (1 or 2): ").strip()

    if choice == "1":
        password = input("Enter password to evaluate: ")
        rating, tips = check_password_strength(password)
        print(f"\nStrength: {rating}")
        for tip in tips:
            print(f"- {tip}")
    elif choice == "2":
        raw_len = input("Password length (default 16): ").strip()
        try:
            length = int(raw_len) if raw_len else 16
        except ValueError:
            length = 16
        print(f"\nGenerated password: {generate_password(length)}")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()
