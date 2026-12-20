
import re
import joblib

from urllib.parse import urlparse


# STEP 1: Load the trained model
saved_data = joblib.load("url_phishing_model.pkl")
model = saved_data["model"]


# STEP 2: Extract features from the entered URL
def extract_features(url):

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.netloc.lower()
    path = parsed.path
    full_url = url.lower()

    features = {
        "URLLength": len(url),
        "DomainLength": len(hostname),
        "IsDomainIP": int(bool(re.fullmatch(
            r"\d{1,3}(\.\d{1,3}){3}", hostname
        ))),
        "IsHTTPS": int(parsed.scheme == "https"),
        "NoOfDots": url.count("."),
        "NoOfHyphens": url.count("-"),
        "NoOfAt": url.count("@"),
        "NoOfQMark": url.count("?"),
        "NoOfEquals": url.count("="),
        "NoOfAmpersand": url.count("&"),
        "NoOfDigits": sum(c.isdigit() for c in url),
        "NoOfSubDomain": max(
            0, len(hostname.split(".")) - 2
        ),
        "HasIPAddress": int(bool(re.search(
            r"\d{1,3}(\.\d{1,3}){3}", hostname
        ))),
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


# STEP 3: Ask the user to enter a URL
url = input("Enter website URL: ").strip()

if not url:
    print("Please enter a URL.")
else:
    features = extract_features(url)

    # STEP 4: Convert features into model input
    import pandas as pd

    input_data = pd.DataFrame([features])

    # STEP 5: Predict the result
    prediction = model.predict(input_data)[0]

    print("\nWebsite URL:", url)

    if prediction == 0:
        print("Result: PHISHING - Suspicious website!")
    else:
        print("Result: LEGITIMATE - Likely genuine website.")

    print("\nNote: This is an ML prediction, not a safety guarantee.")
