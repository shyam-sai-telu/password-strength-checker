
import getpass
import string


def check_password(password):
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Contains lowercase letters": any(
            c in string.ascii_lowercase for c in password
        ),
        "Contains uppercase letters": any(
            c in string.ascii_uppercase for c in password
        ),
        "Contains numbers": any(c.isdigit() for c in password),
        "Contains symbols": any(
            c in string.punctuation for c in password
        ),
    }

    score = sum(checks.values())

    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Moderate"
    else:
        rating = "Strong"

    return checks, rating


def main():
    print("=== Password Strength Checker ===")
    print("Use a sample password, not a real password.")

    password = getpass.getpass("Enter a sample password: ")
    checks, rating = check_password(password)

    print("\nPassword strength:", rating)
    print("\nSecurity checks:")

    for check, passed in checks.items():
        status = "PASS" if passed else "IMPROVE"
        print(f"{status}: {check}")


if __name__ == "__main__":
    main()
