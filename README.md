# Password-Policy-Validation-Engine
# Case Study 9
## Password Policy Validation Engine

### Problem Statement
Develop a Python program to evaluate sample passwords based on minimum length, uppercase, lowercase, digits, special characters, repeated characters, and prohibited-substring rules. Display validation status and explain failed conditions.

### Objectives
- Validate passwords using predefined conditions.
- Check minimum length and character categories.
- Detect repeated consecutive characters.
- Identify prohibited substrings.
- Display validation results with reasons.

### Assumptions
- Minimum length: 8 characters.
- At least one uppercase letter.
- At least one lowercase letter.
- At least one digit.
- At least one special character.
- Three consecutive identical characters are not allowed.
- The substring `password` is prohibited (case-insensitive).

### Algorithm
1. Start.
2. Define the validation function.
3. Read a sample password.
4. Check minimum length.
5. Check uppercase and lowercase characters.
6. Check digits and special characters.
7. Check repeated consecutive characters.
8. Check prohibited substring.
9. Store errors in a list.
10. Display VALID if no errors are found; otherwise display INVALID and reasons.
11. Repeat for all samples.
12. Stop.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Define password rules]
    B --> C[Read sample password]
    C --> D{Length >= 8?}
    D -- No --> E[Add length error]
    D -- Yes --> F[Check character categories]
    E --> F
    F --> G{All categories present?}
    G -- No --> H[Add missing category errors]
    G -- Yes --> I[Check repetition]
    H --> I
    I --> J{3 consecutive identical?}
    J -- Yes --> K[Add repetition error]
    J -- No --> L[Check prohibited substring]
    K --> L
    L --> M{Prohibited word found?}
    M -- Yes --> N[Add prohibited error]
    M -- No --> O{Any errors?}
    N --> O
    O -- Yes --> P[Display INVALID and reasons]
    O -- No --> Q[Display VALID]
    P --> R([End])
    Q --> R
```

### Pseudocode

```text
BEGIN
    FOR each password
        SET errors = empty list
        CHECK length
        CHECK uppercase
        CHECK lowercase
        CHECK digit
        CHECK special character
        CHECK repeated characters
        CHECK prohibited substring

        IF errors is empty
            DISPLAY VALID
        ELSE
            DISPLAY INVALID and errors
        END IF
    END FOR
END
```

### Source Code
Refer to `password_validator.py` in this folder.

### Test Cases

| Test | Input | Expected result |
|---|---|---|
| TC01 | Abc@1234 | VALID |
| TC02 | abc123 | INVALID |
| TC03 | ABC@1234 | INVALID |
| TC04 | Abc@1111 | INVALID |
| TC05 | Password@123 | INVALID |
| TC06 | GoodPass@42 | VALID |

### Sample Output

```text
Password: Abc@1234
Status: VALID

Password: abc123
Status: INVALID
- Password must contain at least 8 characters.
- Missing uppercase letter.
- Missing special character.

Password: ABC@1234
Status: INVALID
- Missing lowercase letter.

Password: Abc@1111
Status: INVALID
- Three consecutive identical characters are not allowed.

Password: Password@123
Status: INVALID
- Prohibited substring 'password' found.

Password: GoodPass@42
Status: VALID
```

### Output Screenshots
Place your program execution screenshots in the `output-screenshots` folder.

### Conclusion
The Password Policy Validation Engine successfully validates sample passwords using Python conditional statements, loops, string methods, and lists. It identifies rule violations and provides clear explanations for invalid passwords.
```

