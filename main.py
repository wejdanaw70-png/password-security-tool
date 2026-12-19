import re
import secrets
import string


def check_password_strength(password: str) -> tuple[str, list[str]]:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("يفضل أن تكون كلمة المرور 12 حرفاً على الأقل.")
    else:
        feedback.append("كلمة المرور قصيرة جداً (أقل من 8 أحرف).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("أضيفي حرفاً كبيراً (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("أضيفي حرفاً صغيراً (a-z).")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("أضيفي رقماً (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\]", password):
        score += 1
    else:
        feedback.append("أضيفي رمزاً خاصاً (مثل !@#$%).")

    if score >= 6:
        return "قوية جداً (Very Strong)", feedback
    elif score >= 4:
        return "متوسطة (Moderate)", feedback
    else:
        return "ضعيفة (Weak)", feedback


def generate_secure_password(length: int = 16) -> str:
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main():
    print("=== Password Security Tool ===")
    print("1) فحص قوة كلمة مرور")
    print("2) توليد كلمة مرور آمنة")
    choice = input("اختاري رقم العملية (1 أو 2): ").strip()

    if choice == "1":
        pwd = input("أدخلي كلمة المرور للفحص: ")
        rating, tips = check_password_strength(pwd)
        print(f"\nالنتيجة: {rating}")
        if tips:
            print("توصيات للتحسين:")
            for tip in tips:
                print(f"- {tip}")
    elif choice == "2":
        raw_len = input("طول كلمة المرور المطلوب (افتراضي 16): ").strip()
        length = int(raw_len) if raw_len.isdigit() and int(raw_len) >= 8 else 16
        print(f"\nكلمة المرور المقترحة:\n{generate_secure_password(length)}")
    else:
        print("خيار غير صحيح.")


if __name__ == "__main__":
    main()
