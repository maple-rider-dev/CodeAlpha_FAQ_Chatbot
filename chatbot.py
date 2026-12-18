import os
import re

import nltk
import pandas as pd
import random
from smalltalk import SMALL_TALK
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK data (only downloads the first time)
for package in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    nltk.download(package, quiet=True)


FALLBACK = (
    "Sorry, I didn't understand that. Could you rephrase your question? "
    "You can also contact support at support@example.com."
)


class FAQChatbot:
    def __init__(self, csv_path=None, threshold=0.25):
        if csv_path is None:
            csv_path = os.path.join(os.path.dirname(__file__), "faqs.csv")

        self.threshold = threshold
        self.stop_words = set(stopwords.words("english"))
        self.lemmatizer = WordNetLemmatizer()

        # 1. Load FAQs
        self.df = pd.read_csv(csv_path)

        # 2. Preprocess every FAQ question
        self.df["clean"] = self.df["question"].apply(self.preprocess)

        # 3. Convert questions into TF-IDF number vectors
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.faq_vectors = self.vectorizer.fit_transform(self.df["clean"])

    def preprocess(self, text):
        text = text.lower()                           # lowercase
        text = re.sub(r"[^a-z0-9\s]", " ", text)      # remove punctuation
        tokens = word_tokenize(text)                  # split into words
        tokens = [
            self.lemmatizer.lemmatize(t)              # "returns" -> "return"
            for t in tokens
            if t not in self.stop_words               # remove "the", "is", ...
        ]
        return " ".join(tokens)

    def get_response(self, user_input):
        """Returns (answer, similarity_score)."""
        user_input = user_input.strip()
        if not user_input:
            return "Please type a question.", 0.0

        # Greetings and thanks
        key = re.sub(r"[^a-z\s]", "", user_input.lower())   # remove punctuation and digits
        key = re.sub(r"(.)\1{2,}", r"\1", key)              # "okkkk" -> "ok", "hiii" -> "hi"
        key = re.sub(r"\s+", " ", key).strip()              # fix extra spaces
        if key in SMALL_TALK:
            return random.choice(SMALL_TALK[key]), 1.0

        # Same preprocessing + vectorizing as the FAQs
        clean = self.preprocess(user_input)
        if not clean:
            return FALLBACK, 0.0
        user_vector = self.vectorizer.transform([clean])

        # Compare the user question against all FAQs
        scores = cosine_similarity(user_vector, self.faq_vectors)[0]
        best_index = scores.argmax()
        best_score = float(scores[best_index])

        if best_score < self.threshold:
            return FALLBACK, best_score
        return self.df.iloc[best_index]["answer"], best_score


# Quick terminal test: python chatbot.py
if __name__ == "__main__":
    bot = FAQChatbot()
    print("FAQ Chatbot (type 'quit' to exit)")
    while True:
        q = input("You: ")
        if q.lower() in ("quit", "exit"):
            break
        answer, score = bot.get_response(q)
        print(f"Bot: {answer}   [score: {score:.2f}]")

