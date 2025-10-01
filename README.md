# 🔑 Streamlit Password Generator

A simple yet flexible **password generator dashboard** built with [Streamlit](https://streamlit.io/).  
This project provides three different password generation strategies:

- **PIN Generator**: Creates numeric PIN codes.  
- **Random Password Generator**: Generates secure passwords using customizable character sets.  
- **Memorable Password Generator**: Builds human-friendly passwords from words (from NLTK or a custom file).  

---

## 📂 Project Structure

```
├── dashboard.py
├── src/
│ └── utils/
│ └── password_generators.py
├── data/ # (Optional) word lists for memorable passwords
```


---

## 🚀 Features

### 1. **PIN Generator**
- Choose a length between **4 and 16 digits**.
- One-click generation.

### 2. **Random Password Generator**
- Customize password length (**4–64 characters**).
- Toggle inclusion of:
  - ✅ Numbers
  - ✅ Symbols
  - ✅ Lowercase letters
  - ✅ Uppercase letters

### 3. **Memorable Password Generator**
- Create passwords using **real words** for easier recall.
- Customize:
  - Number of words (**4–12**)
  - Separator (default: `-`)
  - Optional capitalization
- Word sources:
  - **NLTK** word corpus
  - **Custom `.txt` file** uploaded by the user

---

## ⚙️ Installation

1. Clone this repository:

```bash
git clone https://github.com/your-username/password-generator.git
cd password-generator
