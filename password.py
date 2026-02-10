import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Criteria
    length_criteria = len(password) >= 8
    lowercase_criteria = re.search(r"[a-z]", password) is not None
    uppercase_criteria = re.search(r"[A-Z]", password) is not None
    digit_criteria = re.search(r"\d", password) is not None
    special_char_criteria = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    # Scoring
    strength += length_criteria
    strength += lowercase_criteria
    strength += uppercase_criteria
    strength += digit_criteria
    strength += special_char_criteria

    # Remarks based on strength
    if strength == 5:
        remarks = "Strong password 💪"
    elif strength >= 3:
        remarks = "Moderate password 😐"
    else:
        remarks = "Weak password 😟"

    # Detailed feedback
    feedback = []
    if not length_criteria:
        feedback.append("Password should be at least 8 characters.")
    if not lowercase_criteria:
        feedback.append("Include lowercase letters.")
    if not uppercase_criteria:
        feedback.append("Include uppercase letters.")
    if not digit_criteria:
        feedback.append("Include digits.")
    if not special_char_criteria:
        feedback.append("Include special characters.")

    return {
        "strength_score": strength,
        "remarks": remarks,
        "feedback": feedback
    }

# Example usage
password = input("Enter your password: ")
result = check_password_strength(password)

print(f"Strength Score: {result['strength_score']}/5")
print(result['remarks'])
if result['feedback']:
    print("Suggestions:")
    for suggestion in result['feedback']:
        print(f" - {suggestion}")
