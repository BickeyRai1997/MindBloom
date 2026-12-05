"""MindBloom - train the two local NLP models.
Emotion model : GoEmotions  (multi-label, 28 classes)
Stress model  : Dreaddit    (binary: stress / not stress)
Run:  python train.py
"""
import joblib
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics import accuracy_score, f1_score, classification_report

# ---------- Emotion (GoEmotions) ----------
print("Loading GoEmotions...")
go = pd.read_excel("GoEmotions_dataset.xlsx", sheet_name=["train", "validation", "test", "Emotion list"])
emotions = go["Emotion list"]["emotion"].tolist()

def to_ids(s):
    return [int(i) for i in str(s).split(",")]

tr, te = go["train"], go["test"]
mlb = MultiLabelBinarizer(classes=range(len(emotions)))
y_tr = mlb.fit_transform(tr["emotion_ids"].map(to_ids))
y_te = mlb.transform(te["emotion_ids"].map(to_ids))

emo_vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
X_tr = emo_vec.fit_transform(tr["text"].fillna("").astype(str))
X_te = emo_vec.transform(te["text"].fillna("").astype(str))

emo_clf = OneVsRestClassifier(LogisticRegression(max_iter=1000, C=4, class_weight="balanced"), n_jobs=-1)
emo_clf.fit(X_tr, y_tr)
pred = emo_clf.predict(X_te)
print("\nEMOTION model - test set")
print("  micro F1:", round(f1_score(y_te, pred, average="micro"), 3))
print("  macro F1:", round(f1_score(y_te, pred, average="macro"), 3))
print(classification_report(y_te, pred, target_names=emotions, zero_division=0))
joblib.dump({"vec": emo_vec, "clf": emo_clf, "labels": emotions}, "emotion_model.joblib")

# ---------- Stress (Dreaddit) ----------
print("Loading Dreaddit...")
dr = pd.read_excel("Dreaddit_dataset.xlsx", sheet_name=["train", "test"])
tr, te = dr["train"], dr["test"]
str_vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
X_tr = str_vec.fit_transform(tr["text"].fillna("").astype(str))
X_te = str_vec.transform(te["text"].fillna("").astype(str))
str_clf = LogisticRegression(max_iter=1000, C=2)
str_clf.fit(X_tr, tr["label"])
pred = str_clf.predict(X_te)
print("\nSTRESS model - test set")
print("  accuracy:", round(accuracy_score(te["label"], pred), 3))
print("  F1      :", round(f1_score(te["label"], pred), 3))
joblib.dump({"vec": str_vec, "clf": str_clf}, "stress_model.joblib")
print("\nSaved emotion_model.joblib and stress_model.joblib")
