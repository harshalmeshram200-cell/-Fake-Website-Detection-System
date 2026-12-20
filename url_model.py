
import re
import pandas as pd
import joblib

from urllib.parse import urlparse
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# STEP 1: Extract features from a URL
def extract_features(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.netloc.lower()
    path = parsed.path
    full_url = url.lower()

    features = {
        "URLLength": len(url),
        "DomainLength": len(hostname),
        "IsDomainIP": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", hostname))),
        "IsHTTPS": int(parsed.scheme == "https"),
        "NoOfDots": url.count("."),
        "NoOfHyphens": url.count("-"),
        "NoOfAt": url.count("@"),
        "NoOfQMark": url.count("?"),
        "NoOfEquals": url.count("="),
        "NoOfAmpersand": url.count("&"),
        "NoOfDigits": sum(c.isdigit() for c in url),
        "NoOfSubDomain": max(0, hostname.split(".").__len__() - 2),
        "HasIPAddress": int(bool(re.search(r"\d{1,3}(\.\d{1,3}){3}", hostname))),
        "HasLoginWord": int("login" in full_url),
        "HasVerifyWord": int("verify" in full_url),
        "HasUpdateWord": int("update" in full_url),
        "HasSecureWord": int("secure" in full_url),
        "HasAccountWord": int("account" in full_url),
        "HasPasswordWord": int("password" in full_url),
        "HasDoubleSlashInPath": int("//" in path),
        "HasPercentEncoding": int("%" in full_url),
    }

    return features


# STEP 2: Load dataset
df = pd.read_csv("PhiUSIIL_Phishing_URL_Dataset.csv")

# Keep only features that can be extracted directly from URLs
feature_names = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "IsHTTPS",
    "NoOfDots",
    "NoOfHyphens",
    "NoOfAt",
    "NoOfQMark",
    "NoOfEquals",
    "NoOfAmpersand",
    "NoOfDigits",
    "NoOfSubDomain",
    "HasIPAddress",
    "HasLoginWord",
    "HasVerifyWord",
    "HasUpdateWord",
    "HasSecureWord",
    "HasAccountWord",
    "HasPasswordWord",
    "HasDoubleSlashInPath",
    "HasPercentEncoding",
]

# Dataset labels: 0 = phishing, 1 = legitimate
X = df["URL"].apply(extract_features).apply(pd.Series)
y = df["label"]

print("URL features extracted:", X.shape)
print("Dataset loaded successfully!")


# STEP 3: Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# STEP 4: Create and train the model
model = make_pipeline(
    SimpleImputer(strategy="median"),
    RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    )
)

print("Training URL-based model...")
model.fit(X_train, y_train)


# STEP 5: Evaluate
predictions = model.predict(X_test)

print("\nURL-based Model Accuracy:",
      round(accuracy_score(y_test, predictions) * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    labels=[0, 1],
    target_names=["Phishing", "Legitimate"],
    zero_division=0
))


# STEP 6: Save model and feature names
joblib.dump(
    {
        "model": model,
        "feature_names": feature_names
    },
    "url_phishing_model.pkl"
)

print("\nURL-based model saved successfully!")
print("Saved as: url_phishing_model.pkl")
