
import re
import joblib
import pandas as pd
import streamlit as st
from urllib.parse import urlparse


# 1. Configure the page
st.set_page_config(
    page_title="Fake Website Detector",
    page_icon="🛡️",
    layout="centered"
)


# 2. Load the trained model
@st.cache_resource
def load_model():
    saved_data = joblib.load("url_phishing_model.pkl")
    return saved_data["model"]


try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "Model file not found. Keep url_phishing_model.pkl "
        "in the same project folder as this Python file."
    )
    st.stop()


# 3. Extract features from a URL
def extract_features(url):
    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    hostname = (parsed.hostname or "").lower()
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


# 4. Display the app
st.title("🛡️ Fake Website Detection")
st.write(
    "Enter a website URL to check its predicted category "
    "using a Machine Learning model."
)

st.info(
    "This is an experimental prediction tool. "
    "It cannot guarantee website safety."
)

url = st.text_input(
    "Enter Website URL",
    placeholder="https://www.example.com"
)


# 5. Predict the website category
if st.button("🔍 Check Website", use_container_width=True):

    if not url.strip():
        st.warning("Please enter a website URL.")

    else:
        entered_url = url.strip()

        if not entered_url.startswith(("http://", "https://")):
            entered_url = "https://" + entered_url

        parsed = urlparse(entered_url)

        if (
            not parsed.hostname
            or "." not in parsed.hostname
            or " " in parsed.hostname
        ):
            st.error(
                "Enter a valid-looking URL, "
                "such as https://www.example.com"
            )

        else:
            try:
                features = extract_features(entered_url)
                input_data = pd.DataFrame([features])

                prediction = model.predict(input_data)[0]

                st.subheader("Detection Result")

                if prediction == 0:
                    st.error(
                        "⚠️ PHISHING — The model flags this "
                        "URL as suspicious."
                    )
                elif prediction == 1:
                    st.success(
                        "✅ LEGITIMATE — The model classifies "
                        "this URL as likely genuine."
                    )

                st.caption(
                    "Do not rely on this result alone to decide "
                    "whether a website is safe."
                )

            except Exception as error:
                st.error(f"Prediction error: {error}")
                
                
# command to run this app...
# python -m streamlit run "fake_website _detector_app.py"

