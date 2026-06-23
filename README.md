# 🔐 Password Complexity Checker & Secure Password Generator

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Password%20Security-red?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-Educational-orange?style=for-the-badge)

### 🚀 Strengthen Password Security with Advanced Analysis & Secure Generation

</div>

---

## 📖 About The Project

In today's digital world, weak passwords remain one of the most common security vulnerabilities. This project provides an **Advanced Password Complexity Checker** that evaluates password strength using multiple security metrics and offers detailed feedback to help users create stronger, more secure passwords.

The application also includes a **Secure Password Generator** capable of creating highly randomized passwords that meet modern cybersecurity standards.

---

## ✨ Key Features

### 🔍 Password Analysis

Evaluate password security based on:

✔️ Password Length
✔️ Uppercase Letters (A-Z)
✔️ Lowercase Letters (a-z)
✔️ Numeric Characters (0-9)
✔️ Special Characters (!@#$%^&*)
✔️ Entropy Calculation
✔️ Common Password Detection
✔️ Sequential Pattern Detection
✔️ Repeated Character Detection

---

### 📊 Password Strength Scoring

Every password receives a score between **0 and 100**.

| Score       | Security Level |
| ----------- | -------------- |
| 🔴 0 - 29   | Very Weak      |
| 🟠 30 - 49  | Weak           |
| 🟡 50 - 69  | Medium         |
| 🟢 70 - 89  | Strong         |
| 🔵 90 - 100 | Very Strong    |

---

### 🎲 Secure Password Generator

Generate strong passwords containing:

* 🔠 Uppercase Letters
* 🔡 Lowercase Letters
* 🔢 Numbers
* 🔣 Special Characters
* 📏 Custom Length

Example:

```text
A@7f#M9x!Q2$kL8%
```

---

### 🧠 Entropy-Based Security Assessment

The tool calculates **password entropy** to estimate resistance against:

* Brute Force Attacks
* Dictionary Attacks
* Credential Stuffing Attempts

Higher entropy = Stronger Password Security 🔒

---

### 🚨 Smart Pattern Detection

Detects weak password patterns such as:

#### Sequential Patterns

```text
12345
abcde
ABCDE
```

#### Repeated Characters

```text
aaa
111
$$$$
```

#### Common Passwords

```text
password
admin
123456
qwerty
abc123
```

---

### 📝 Password History Logging

Stores analysis records locally for future review.

```text
password_history.txt
```

---

## 🛠️ Tech Stack

| Technology    | Purpose             |
| ------------- | ------------------- |
| Python 3      | Core Development    |
| Regex         | Pattern Matching    |
| Math Module   | Entropy Calculation |
| Random Module | Password Generation |
| File Handling | History Logging     |

---

## 📂 Project Structure

```text
Advanced-Password-Checker/
│
├── password_checker.py
├── password_history.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/advanced-password-checker.git
```

### 2️⃣ Navigate to Project Folder

```bash
cd advanced-password-checker
```

### 3️⃣ Run Application

```bash
python password_checker.py
```

---

## 🚀 Application Menu

```text
==========================================
 ADVANCED PASSWORD COMPLEXITY CHECKER
==========================================

1. Analyze Password
2. Generate Strong Password
3. View History
4. Exit

==========================================
```

---

## 🔍 Example Analysis

### Input

```text
Password123!
```

### Output

```text
==================================================
Strength Score : 85/100
Strength Level : STRONG
Entropy        : 78.50 bits

Feedback:
✔ Password contains uppercase letters
✔ Password contains lowercase letters
✔ Password contains numbers
✔ Password contains special characters

==================================================
```

---

## 🎯 Learning Objectives

This project demonstrates practical implementation of:

* 🔐 Password Security Principles
* 🛡️ Cybersecurity Fundamentals
* 📊 Entropy Analysis
* 🧮 Mathematical Security Metrics
* 📝 File Handling
* 🔍 Pattern Recognition
* 🐍 Python Programming
* 💻 Command-Line Application Development

---

## 🌟 Future Enhancements

Planned upgrades include:

* 🎨 Graphical User Interface (GUI)
* 🌐 Password Breach Detection API
* 📄 PDF Security Reports
* 📊 Password Strength Visualization Charts
* 🔑 Password Hashing Support
* ☁️ Cloud Database Integration
* 📱 Cross-Platform Desktop Application

---

## 📈 Security Workflow

```text
User Password
       │
       ▼
Password Analysis
       │
 ┌─────┼─────┐
 ▼     ▼     ▼
Length Characters Patterns
Check   Check   Check
       │
       ▼
Entropy Calculation
       │
       ▼
Security Score
       │
       ▼
Strength Classification
       │
       ▼
User Feedback
```

---

## 👨‍💻 Author

## ANBARASAN E

### Cyber Security Intern Prodegy Infotech

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a star!

🔐 Secure Passwords • 🛡️ Strong Security • 🚀 Better Protection

</div>
