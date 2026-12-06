# Password Complexity Checker

**ProDigy Infotech – Task 03**

A Python command-line tool that assesses password strength and gives feedback.

## Features
- Checks **length**, **uppercase**, **lowercase**, **numbers** and **special characters**
- Detects common passwords, repeated characters (`aaa`) and sequences (`1234`, `qwerty`)
- Gives a **score out of 100** and a strength rating: Very Weak / Weak / Moderate / Strong / Very Strong
- Shows actionable feedback to improve the password
- Password input is hidden while typing (`getpass`)
- No external dependencies

## Usage
```bash
python password_checker.py
```

Example:
```
Enter a password to check:
Strength : Strong
Score    : 75/100  [###############-----]
Feedback :
  - Make it 12 or more characters for better security.
```

## Scoring
| Criteria | Points |
|---|---|
| Length (8 / 12 / 16+) | 20 / 32 / 40 |
| Lowercase, uppercase, digit, special char | 15 each |
| Repeats / sequences | -10 each |
| Common password | capped at 10 |

## Run tests
```bash
python -m unittest test_password_checker.py -v
```

## Use as a module
```python
from password_checker import check_password
print(check_password("MyP@ssw0rd!2024"))
```