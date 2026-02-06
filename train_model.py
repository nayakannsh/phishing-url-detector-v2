import re
import pickle
import pandas as pd
from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


def extract_features(url):
    features = []

    features.append(len(url))
    features.append(1 if urlparse(url).scheme == "https" else 0)

    special_chars = ['@', '-', '?', '=', '//']
    count = 0
    for char in special_chars:
        count += url.count(char)
    features.append(count)

    features.append(url.count('.'))

    ip_pattern = re.compile(
        r'((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}'
    )
    features.append(1 if ip_pattern.search(url) else 0)

    return features


# ---------- Load Dataset ----------
data = pd.read_csv("data.csv")
data = data.dropna()
data["label"] = data["label"].astype(int)

# ---------- Feature Matrix ----------
X = data["url"].apply(extract_features).tolist()
y = data["label"]

# ---------- Train-Test Split ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------- Train Model ----------
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# ---------- Evaluate ----------
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy * 100, 2), "%")

# ---------- Save Model ----------
with open("phishing_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved as phishing_model.pkl")