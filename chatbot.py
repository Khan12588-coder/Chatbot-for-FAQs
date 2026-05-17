"""
chatbot.py
-----------
Core FAQ Chatbot logic.
- Loads FAQs from a JSON file
- Preprocesses text using NLTK (tokenize, lowercase, remove stopwords, lemmatize)
- Vectorizes questions using TF-IDF
- Matches user query with the most similar FAQ using Cosine Similarity
"""

import json
import os
import string
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------- One-time NLTK resource downloads ----------
def _ensure_nltk_resources():
    """Download required NLTK resources if not already present."""
    resources = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, pkg in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(pkg, quiet=True)


_ensure_nltk_resources()


class FAQChatbot:
    """A simple FAQ chatbot using TF-IDF and Cosine Similarity."""

    def __init__(self, faq_path: str = "faqs.json", threshold: float = 0.20):
        self.faq_path = faq_path
        self.threshold = threshold  # below this, we say "I don't know"
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

        self.questions = []
        self.answers = []
        self._load_faqs()

        # Vectorizer trained on preprocessed FAQ questions
        self.vectorizer = TfidfVectorizer()
        processed = [self._preprocess(q) for q in self.questions]
        self.faq_vectors = self.vectorizer.fit_transform(processed)

    # ---------- Data loading ----------
    def _load_faqs(self):
        if not os.path.exists(self.faq_path):
            raise FileNotFoundError(f"FAQ file not found: {self.faq_path}")
        with open(self.faq_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for item in data.get("faqs", []):
            self.questions.append(item["question"])
            self.answers.append(item["answer"])

    # ---------- NLP preprocessing ----------
    def _preprocess(self, text: str) -> str:
        """
        Lowercase -> remove punctuation -> tokenize ->
        remove stopwords -> lemmatize -> rejoin.
        """
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        tokens = word_tokenize(text)
        cleaned = [
            self.lemmatizer.lemmatize(tok)
            for tok in tokens
            if tok not in self.stop_words and tok.isalpha()
        ]
        return " ".join(cleaned)

    # ---------- Matching ----------
    def get_response(self, user_query: str):
        """
        Returns dict: {answer, matched_question, confidence}
        If confidence is below threshold, returns a fallback answer.
        """
        if not user_query or not user_query.strip():
            return {
                "answer": "Please type a question so I can help you.",
                "matched_question": None,
                "confidence": 0.0,
            }

        processed_query = self._preprocess(user_query)
        query_vec = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vec, self.faq_vectors).flatten()

        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score < self.threshold:
            return {
                "answer": (
                    "I'm sorry, I couldn't find a relevant answer to your question. "
                    "Could you please rephrase or ask something else?"
                ),
                "matched_question": None,
                "confidence": best_score,
            }

        return {
            "answer": self.answers[best_idx],
            "matched_question": self.questions[best_idx],
            "confidence": best_score,
        }

    def top_matches(self, user_query: str, k: int = 3):
        """Return top-k matching FAQs (useful for 'Did you mean...' suggestions)."""
        processed_query = self._preprocess(user_query)
        query_vec = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vec, self.faq_vectors).flatten()
        top_idx = similarities.argsort()[::-1][:k]
        return [
            {
                "question": self.questions[i],
                "answer": self.answers[i],
                "confidence": float(similarities[i]),
            }
            for i in top_idx
        ]


# ---------- Quick CLI test ----------
if __name__ == "__main__":
    bot = FAQChatbot("faqs.json")
    print("FAQ Chatbot (CLI mode). Type 'exit' to quit.\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in {"exit", "quit", "bye"}:
            print("Bot: Goodbye!")
            break
        result = bot.get_response(user)
        print(f"Bot: {result['answer']}")
        if result["matched_question"]:
            print(f"     (matched: '{result['matched_question']}' "
                  f"| confidence: {result['confidence']:.2f})\n")
        else:
            print()
