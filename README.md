# 📝 AI Grammar and Spelling Checker

An AI-powered web application that automatically detects and corrects spelling and grammar mistakes in real time using **Natural Language Processing (NLP)**. The application provides users with accurate corrections and suggestions through an intuitive web interface.

---

## 📌 Features

* ✅ Real-time spelling correction
* ✅ Grammar error detection and correction
* ✅ AI-powered text analysis
* ✅ User-friendly web interface
* ✅ Fast and accurate text processing
* ✅ Supports English text correction

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3

### Backend

* Python
* Flask

### AI / NLP Libraries

* TextBlob
* PySpellChecker
* LanguageTool API

---

## 📂 Project Structure

```
AI-Grammar-and-Spelling-Checker/
│
├── app.py                 # Flask backend
├── templates/
│   └── index.html         # User interface
├── static/
│   └── style.css          # Styling
├── requirements.txt
├── README.md
└── screenshots/
```

---

## ⚙️ How It Works

1. The user opens the web application.
2. The user enters text into the input box.
3. The text is submitted to the Flask backend (`app.py`).
4. The backend processes the input using:

   * **SpellChecker** → Detects and corrects spelling mistakes.
   * **TextBlob** → Performs text processing and language analysis.
   * **LanguageTool API** → Detects grammar mistakes and suggests corrections.
5. The corrected text is generated.
6. The final corrected output is displayed on the webpage.

---

## 🔄 Project Workflow

```
User
   │
   ▼
index.html
   │
   ▼
Flask (app.py)
   │
   ├── SpellChecker
   ├── TextBlob
   └── LanguageTool API
   │
   ▼
Corrected Text
   │
   ▼
Display Result (index.html)
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/AI-Grammar-and-Spelling-Checker.git
```

### Navigate to the Project Folder

```bash
cd AI-Grammar-and-Spelling-Checker
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📦 Required Libraries

```text
Flask
TextBlob
pyspellchecker
language-tool-python
```

Install manually if needed:

```bash
pip install Flask
pip install textblob
pip install pyspellchecker
pip install language-tool-python
```

---

## 📸 Output

The application displays:

* Original Text
* Corrected Text
* Spelling Corrections
* Grammar Corrections

---

## 🎯 Future Enhancements

* Multi-language support
* Voice-to-text correction
* Grammar explanation for each correction
* Document upload (.txt, .docx, .pdf)
* AI writing suggestions
* Dark mode
* Mobile-responsive interface

---

## 👩‍💻 Author

**Hrithika V**

B.Sc. Computer Science (Artificial Intelligence & Data Science)

Aspiring AI/ML Engineer | Data Analyst | Python Developer

---

## 📄 License

This project is developed for educational and learning purposes.

