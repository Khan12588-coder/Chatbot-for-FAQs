# 🤖 CodeAlpha — FAQ Chatbot (Task 2)

An intelligent FAQ Chatbot built using **Natural Language Processing (NLP)** that understands user questions and provides the most relevant answer from a curated FAQ knowledge base.

> **Internship:** CodeAlpha — Artificial Intelligence Internship
> **Task:** Task 2 — Chatbot for FAQs

---

## 📌 Features

- 🧠 **NLP-powered** text preprocessing using **NLTK** (tokenization, stopword removal, lemmatization)
- 📊 **TF-IDF Vectorization** + **Cosine Similarity** for matching user queries with FAQs
- 💬 **Beautiful chat UI** built with **Streamlit**
- 🎯 **Confidence score** shown for every answer
- 🛟 **Fallback handling** when no good match is found
- 📝 **Sample question buttons** in sidebar for quick testing
- 🗑️ **Clear chat** functionality

---

## 🧱 Project Structure

```
CodeAlpha_FAQChatbot/
│
├── app.py              # Streamlit web UI
├── chatbot.py          # Core NLP + matching logic
├── faqs.json           # FAQ dataset (Q&A pairs)
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

---

## ⚙️ How It Works

1. **Load FAQs** from `faqs.json` (questions + answers).
2. **Preprocess** each question:
   - Lowercase
   - Remove punctuation
   - Tokenize using NLTK
   - Remove stopwords
   - Lemmatize using WordNet
3. **Vectorize** all FAQ questions using **TF-IDF**.
4. When a user asks a question:
   - Apply the same preprocessing
   - Transform using the TF-IDF vectorizer
   - Compute **Cosine Similarity** with all FAQ vectors
   - Return the answer of the most similar FAQ (above a confidence threshold)

---

## 🚀 Setup & Run (in VS Code)

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/CodeAlpha_FAQChatbot.git
cd CodeAlpha_FAQChatbot
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
```

**Activate it:**
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **Windows (CMD):** `venv\Scripts\activate.bat`
- **macOS / Linux:** `source venv/bin/activate`

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit app
```bash
streamlit run app.py
```

The app will open automatically in your default browser at `http://localhost:8501`.

### 5. (Optional) Run the CLI version
```bash
python chatbot.py
```

> **Note:** On the first run, NLTK will automatically download the required resources (`punkt`, `stopwords`, `wordnet`). This is a one-time step.

---

## 🧪 Example Questions

Try asking the bot:

- *"How do I apply for admission?"*
- *"Tell me about hostel facilities."*
- *"Are there any scholarships?"*
- *"What time does the library open?"*
- *"Which companies come for placement?"*

---

## 🛠️ Tech Stack

| Component        | Technology                  |
|------------------|-----------------------------|
| Language         | Python 3.9+                 |
| NLP              | NLTK (Tokenizer, Lemmatizer)|
| Vectorization    | scikit-learn (TF-IDF)       |
| Similarity       | Cosine Similarity           |
| UI Framework     | Streamlit                   |

---

## 📸 Screenshots

> *Add screenshots of your running chatbot here after testing.*

---

## 🎓 What I Learned

- Text preprocessing techniques in NLP
- How TF-IDF converts text into numerical features
- Using cosine similarity for semantic-ish matching
- Building interactive web apps quickly with Streamlit
- Structuring an end-to-end ML project

---

## 👤 Author

**Your Name**
- 🎓 CodeAlpha AI Intern
- 🔗 [LinkedIn](https://www.linkedin.com/in/your-profile)
- 💻 [GitHub](https://github.com/your-username)

---

## 📜 License

This project is created as part of the **CodeAlpha AI Internship Program** for educational purposes.

---

⭐ *If you found this project helpful, please consider giving it a star on GitHub!*
