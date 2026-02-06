import re
import pickle
from urllib.parse import urlparse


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


# ---------- Load Model ----------
with open("phishing_model.pkl", "rb") as file:
    model = pickle.load(file)

print("\n🔎 Phishing URL Detector")

# ---------- User Input ----------
url = input("Enter URL to check: ").strip()

# ---------- Prediction ----------
features = extract_features(url)
result = model.predict([features])[0]

if result == 1:
    print("⚠️  Phishing URL Detected")
else:
    print("✅ Legitimate URL")