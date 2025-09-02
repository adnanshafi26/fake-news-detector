import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# download stopwords if not already
nltk.download("stopwords", quiet=True)

# fake dataset (for demo) - in real world, train with a bigger dataset
X_train = [
    "Breaking news! Elections results are out and verified.",
    "Government announces new health care plan for citizens.",
    "Aliens landed in New York City yesterday night!",
    "Click here to win a free iPhone now!",
]
y_train = [1, 1, 0, 0]  # 1 = Real, 0 = Fake

# preprocess
stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = text.lower()
    text = " ".join([w for w in text.split() if w not in stop_words])
    return text

X_train_clean = [clean_text(t) for t in X_train]

# vectorizer + model
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X_train_clean)

model = LogisticRegression()
model.fit(X_vec, y_train)

def predict_news(text):
    text_clean = clean_text(text)
    text_vec = vectorizer.transform([text_clean])
    pred = model.predict(text_vec)[0]
    return "Real" if pred == 1 else "Fake"
