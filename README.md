# FAQ Chatbot

CodeAlpha AI internship, Task 2. Answers cybersecurity FAQs in a chat window.

## How it works
1. NLTK tokenizes and stems the text; punctuation and stop words are removed.
2. Questions become TF-IDF vectors.
3. Cosine similarity picks the closest FAQ; low scores get a fallback reply.

It matches words, not meaning, so a question worded very differently may not match.

## Run
```
pip install -r requirements.txt
python app.py
python -m unittest
```
