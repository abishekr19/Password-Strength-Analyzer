
import re
import string

def check_password_strength(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    
    # Check commonly used passwords
    common_passwords = [
        "password",
        "password123",
        "password123",
        "123456",
        "12345678",
        "admin",
        "qwerty",
        "welcome123"
    ]

    if password.lower() in common_passwords:
        strength = "Weak"
        suggestions.append("Avoid commonly used passwords.")
    
    # Check repeated characters
    if re.search(r"(.)\1{2,}", password):
        strength = "Weak"
        suggestions.append("Avoid repeating the same character three or more times.")

    # Additional password length check
    if len(password) < 6:
        suggestions.append("Password is too short. Use at least 8 characters.")
    elif len(password) >= 12:
        print("Password length: Excellent")
    else:
        print("Password length: Acceptable")


    # Calculate password strength percentage
    percentage = (score / 5) * 100

    return strength, suggestions, percentage

# Main program
print("=" * 45)
print("       PASSWORD STRENGTH ANALYZER")
print("=" * 45)

password = input("\nEnter your password: ")

strength, suggestions, percentage = check_password_strength(password)

print("\n" + "-" * 45)
print("           ANALYSIS RESULT")
print("-" * 45)

print("Password Strength :", strength)
print("Security Score    :", percentage, "%")

if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! Your password is strong.")

print("-" * 45)
print("       Analysis Completed Successfully")
print("=" * 45)

