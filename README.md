# PRODIGY_CS_03 — Password Complexity Checker 🔐

This project was developed as part of my **Prodigy InfoTech Cyber Security Internship (Task 03)**.

It is a **Password Complexity Checker** built using Python that evaluates the strength of a password based on:

- Length  
- Use of uppercase letters  
- Use of lowercase letters  
- Use of digits  
- Use of special characters  
- Simple pattern checks (only letters, only numbers, common weak passwords)

The tool provides **feedback messages** to help users create stronger passwords.

---

## 📌 Features

- Checks password length (recommends 12+ characters)
- Verifies presence of:
  - ✅ Lowercase letters (a–z)
  - ✅ Uppercase letters (A–Z)
  - ✅ Digits (0–9)
  - ✅ Special characters (`! @ # $ % & *` etc.)
- Detects very simple passwords like:
  - `password`, `admin`, `123456`, `qwerty`
- Gives an overall strength rating:
  - **Weak**
  - **Medium**
  - **Strong**
  - **Very Strong**
- Provides clear feedback on how to improve the password

---

## 🧠 How It Works

The program assigns a **score** based on:

- Password length:
  - `< 8` characters → not recommended  
  - `8–11` characters → okay  
  - `12+` characters → strong
- Presence of:
  - lowercase letters  
  - uppercase letters  
  - digits  
  - special characters  

The final score is mapped to a strength label:

- `Weak`
- `Medium`
- `Strong`
- `Very Strong`

Additionally, it adds feedback like:

- “Use at least 8 characters (12 or more is better).”
- “Add some uppercase letters (A–Z).”
- “Add at least one number (0–9).”
- “Add a special character (e.g. ! @ # $ % & *).”

---

## 🛠️ Technologies Used

| Component | Technology |
|----------|------------|
| Language | Python 3 |
| Type | Console-based Application |

---

## ▶️ How to Run

1. Make sure Python is installed. Check with:
   ```bash
   python --version
2.Clone this repository or download the file:git clone https://github.com/Vinitha024/PRODIGY_CS_03.git
cd PRODIGY_CS_03
3.Run the script:python password_complexity_checker.py
4.Enter a password when prompted.
Type q to exit the program.

#Preview
<img width="1195" height="765" alt="Screenshot 113658" src="https://github.com/user-attachments/assets/6b9100a6-2c8a-45fe-9be1-130af2b2923e" />


------------------------------------

📚 Learning Outcomes

From this task, I learned:
- How to design password strength rules
- How to analyze passwords using Python (conditions, loops, string methods)
- Basic secure password recommendations
- How to structure and document a Python project for cybersecurity tasks

---

## 📚 Learning Outcomes

Through this task, I learned:

- Basic cryptography concepts
- How Caesar Cipher encryption works
- GUI development using Python Tkinter
- Using Git and GitHub for version control
- Professional documentation practices

---

## 🧑‍💻 Author

**Vinitha G**  
Cybersecurity Student | Prodigy InfoTech Intern  
GitHub Profile: [@Vinitha024](https://github.com/Vinitha024)

---

### 🌟 Internship Task Completed Successfully!

