# Password Strength Analyzer 🔐

## 📌 Project Overview

The **Password Strength Analyzer** is a Python-based cybersecurity tool designed to evaluate password strength using multiple security validation techniques.

It helps users identify weak passwords and provides actionable suggestions to improve password security.

The analyzer evaluates passwords based on length, character complexity, common password detection, and repeated-character patterns. It also provides password strength classification, a percentage-based security score, and improvement recommendations.

## ✨ Features

- **Password Length Validation:** Checks whether the password meets the minimum length requirement.
- **Character Complexity:** Detects uppercase and lowercase letters.
- **Number Detection:** Checks for numerical characters.
- **Special Character Detection:** Verifies the presence of special symbols.
- **Common Password Detection:** Identifies commonly used passwords.
- **Repeated Character Detection:** Detects three or more consecutive repeated characters.
- **Password Strength Classification:** Categorizes passwords as Weak, Medium, or Strong.
- **Security Score Calculation:** Calculates a percentage-based score using five basic security checks.
- **Improvement Suggestions:** Provides recommendations to strengthen weak passwords.

## 🛠️ Technologies Used

- **Python 3** – Core programming language.
- **Regular Expressions (`re` module)** – Used for password pattern validation.
- **String Operations** – Used for character and password analysis.

## 📁 Project Structure

```text
Password_Strength_Analyzer/
│
├── password_analyzer.py    # Main Python program
│
└── README.md               # Project documentation
```

## 🚀 How to Run

### Prerequisites
- Python 3.x installed on your system.

### Steps

**1. Clone the repository**

```bash
git clone https://github.com/abishekr19/Password-Strength-Analyzer.git
```

**2. Navigate to the project directory**

```bash
cd Password-Strength-Analyzer
```

**3. Run the Python program**

```bash
python password_analyzer.py
```

**4. Enter your password**

The program will analyze your password and display:
- Password strength (Weak, Medium, or Strong).
- Security score.
- Suggestions to improve password security.


## 🔐 Password Strength Levels

The analyzer classifies passwords into three categories:

| Strength | Description |
|---|---|
| Weak | Password does not meet sufficient security requirements. |
| Medium | Password meets some security requirements but needs improvement. |
| Strong | Password satisfies all five basic security checks. |

## 🎯 Learning Outcomes

Through this project, the following concepts were learned:

- Understanding password security and best practices.
- Python programming and problem-solving.
- Regular expressions for password validation.
- Conditional statements and logical operations.
- Basic cybersecurity concepts.
- Identifying common and repeated password patterns.
- Developing a simple password analysis tool.

## 👨‍💻 Author

**Abishek R**

## 📜 License

This project is developed for educational purposes.
