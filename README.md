# 📄 Resume Parser

An AI-powered Resume Parser that extracts and structures information from PDF resumes into clean JSON format using Python and LLMs.

---

## 🌐 Overview

The **Resume Parser** automatically analyzes resumes and extracts key details like name, contact info, skills, and experience.

It uses **Groq (LLaMA 3.1)** and **Google Gemini** to process unstructured text with high accuracy.

---

## 🚀 Features

* 📄 PDF Resume Parsing (PyPDF2)
* 🧠 AI-Based Data Extraction (Groq / Gemini)
* 📊 Structured JSON Output
* 🌐 Simple Flask Web Interface
* ⚡ Fast & Lightweight Processing

---

## 🛠️ Tech Stack

* **Language:** Python
* **Framework:** Flask
* **AI Models:** Groq (LLaMA 3.1), Google Gemini
* **Libraries:**

  * requests
  * PyPDF2
  * python-dotenv

---

## 📂 Project Structure

```
Resume-Parser/
│
├── app.py              # Flask app
├── resumeparser.py     # AI + parsing logic
├── uploads/            # Uploaded resumes
├── templates/          # HTML UI
├── static/             # CSS/JS (optional)
├── .env                # API keys (ignored)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repo

```
git clone https://github.com/niranjanparmar/Resume-Parser.git
cd Resume-Parser
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv .venv
```

---

### 3️⃣ Activate Environment

**Windows**

```
.venv\Scripts\activate
```

**Mac/Linux**

```
source .venv/bin/activate
```

---

### 4️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 5️⃣ Setup Environment Variables 🔐

Create `.env` file:

```
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
```

---

### 6️⃣ Run the App

```
python app.py
```

---

### 7️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## 🔄 How It Works

1. Upload PDF resume
2. Extract text using PyPDF2
3. Send text to Groq/Gemini API
4. AI returns structured JSON
5. Display result in UI

---

## 📦 Example Output

```json
{
  "full_name": "John Doe",
  "email": "john@example.com",
  "github": "github.com/johndoe",
  "linkedin": "linkedin.com/in/johndoe",
  "technical_skills": ["Python", "Flask"],
  "soft_skills": ["Communication"],
  "employment_details": [
    {
      "company": "ABC Corp",
      "role": "Developer",
      "years": "2"
    }
  ]
}
```

---

## 🔐 Security

* API keys are stored in `.env`
* `.env` is ignored via `.gitignore`
* Never commit secrets to GitHub
* Use environment variables in production

---

## ⚠️ Important Note

If you accidentally commit API keys:

* Revoke the key immediately
* Remove it from Git history
* Never push secrets again

---

## 📈 Future Improvements

* 📊 ATS Score (Resume Rating)
* 📉 Skill Gap Analysis
* 📄 DOCX Support
* 🌍 Multi-language parsing
* 📤 Export to CSV/Excel

---

## 👨‍💻 Author

**Niranjan Parmar**

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub 🚀
