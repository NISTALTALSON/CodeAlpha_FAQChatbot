"""Matching logic: NLTK preprocessing + TF-IDF + cosine similarity."""
import json
import re
from pathlib import Path

from nltk.stem import PorterStemmer
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

THRESHOLD = 0.3
FALLBACK = "I don't have an answer for that yet. Try asking about phishing, passwords, malware or VPNs."
stemmer = PorterStemmer()


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, then stem."""
    text = re.sub(r"wi-?fi", "wifi", text.lower())
    return [stemmer.stem(t) for t in wordpunct_tokenize(text)
            if t.isalnum() and t not in ENGLISH_STOP_WORDS]


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.json")):
        self.faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        self.vectorizer = TfidfVectorizer(analyzer=preprocess)
        self.matrix = self.vectorizer.fit_transform(f["q"] for f in self.faqs)

    def reply(self, question):
        """Return (answer, similarity score)."""
        scores = cosine_similarity(self.vectorizer.transform([question]), self.matrix)[0]
        best = scores.argmax()
        if scores[best] < THRESHOLD:
            return FALLBACK, float(scores[best])
        return self.faqs[best]["a"], float(scores[best])
