# Password Policy Validation Engine

def validate_password(password):

    errors = []

    # Check minimum length
    if len(password) < 8:
        errors.append("Password must contain at least 8 characters.")

    # Check uppercase letter
    if not any(ch.isupper() for ch in password):
        errors.append("Missing uppercase letter.")

    # Check lowercase letter
    if not any(ch.islower() for ch in password):
        errors.append("Missing lowercase letter.")

    # Check digit
    if not any(ch.isdigit() for ch in password):
        errors.append("Missing digit.")

    # Check special character
    if not any(not ch.isalnum() for ch in password):
        errors.append("Missing special character.")

    # Check three consecutive identical characters
    repeated = False
    for i in range(len(password) - 2):
        if password[i] == password[i + 1] == password[i + 2]:
            repeated = True
            break

    if repeated:
        errors.append("Three consecutive identical characters are not allowed.")

    # Check prohibited substring
    if "password" in password.lower():
        errors.append("Prohibited substring 'password' found.")

    return errors


# Sample passwords for testing
samples = [
    "Abc@1234",
    "abc123",
    "ABC@1234",
    "Abc@1111",
    "Password@123",
    "GoodPass@42"
]

# Process each sample
for pwd in samples:

    print("\nPassword:", pwd)

    result = validate_password(pwd)

    if len(result) == 0:
        print("Status: VALID")
    else:
        print("Status: INVALID")
        for error in result:
            print("-", error)
