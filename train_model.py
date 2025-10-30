# model_service/train_model.py
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

X = [
    "I love this product", "Amazing service", "Best community ever",
    "Click this link to win", "Buy now", "Limited offer http://spam",
    "You are an idiot", "I hate you", "I hope you die"
]
y = [0,0,0,2,2,2,2,2,2]  # 0 acceptable, 2 toxic_or_spam

pipe = Pipeline([("tfidf", TfidfVectorizer()), ("clf", LogisticRegression(max_iter=500))])
pipe.fit(X,y)
joblib.dump(pipe, "model.joblib")
print("Saved model.joblib")

