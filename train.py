"""Entraîne le détecteur de spam SMS : TF-IDF + petit réseau de neurones."""
import csv, json
import joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline

df = pd.read_csv("data/sms.tsv", sep="\t", names=["label", "text"], quoting=csv.QUOTE_NONE)
df = df.drop_duplicates("text")
X_train, X_test, y_train, y_test = train_test_split(
    df.text, df.label, test_size=0.2, random_state=42, stratify=df.label)
model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
    ("mlp", MLPClassifier(hidden_layer_sizes=(32,), max_iter=40, early_stopping=True, random_state=42)),
])
model.fit(X_train, y_train)
pred = model.predict(X_test)
metrics = {"messages": len(df), "test": len(y_test),
           "accuracy": round(accuracy_score(y_test, pred), 4),
           "confusion_matrix_ham_spam": confusion_matrix(y_test, pred).tolist(),
           "report": classification_report(y_test, pred, output_dict=True)}
print(classification_report(y_test, pred, digits=3))
print(metrics["confusion_matrix_ham_spam"], metrics["accuracy"], len(df))
joblib.dump(model, "model/model.joblib", compress=3)
json.dump(metrics, open("model/metrics.json", "w"), indent=2)
