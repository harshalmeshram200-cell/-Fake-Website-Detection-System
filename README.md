
# Fake Website Detection System

## Project Overview

The Fake Website Detection System is a Machine Learning-based cybersecurity application designed to identify and classify websites as legitimate or phishing websites based on URL-related features.

Phishing websites are commonly used by cybercriminals to steal sensitive information such as login credentials, banking details, and personal data.

This project uses Machine Learning techniques to analyze website URLs and their extracted features to detect potentially malicious websites.

An interactive Streamlit web application allows users to enter a website URL and receive a prediction about whether the website is legitimate or suspicious.

## Objectives

- Detect phishing and fraudulent websites using Machine Learning.
- Classify URLs as legitimate or phishing.
- Analyze URL-based features to identify suspicious website patterns.
- Develop a reliable classification model.
- Build an interactive web application using Streamlit.
- Demonstrate the practical application of Machine Learning in cybersecurity.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Machine Learning
- Cybersecurity

## Dataset Information

The project uses a website phishing detection dataset containing URL-related features for identifying legitimate and phishing websites.

Dataset Dimensions:

- Total Records: 235,795
- Total Features: 56
- Legitimate Websites: 134,850
- Phishing Websites: 100,945

Target Classification:

- Label 1: Legitimate Website
- Label 0: Phishing Website

The dataset contains various features extracted from website URLs and related website characteristics to help distinguish between legitimate and malicious websites.

## Machine Learning Model

The project follows these steps:

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis
4. Feature Selection
5. Model Training
6. Model Evaluation
7. Prediction Testing
8. Model Deployment using Streamlit

The trained classification model achieved approximately 99.5% accuracy on the evaluated dataset.

## Key Features

- URL-based phishing detection.
- Legitimate and phishing website classification.
- Machine Learning-based predictions.
- Automated analysis of website-related features.
- Interactive Streamlit web application.
- Instant prediction results.
- User-friendly interface.

## Application Features

- Enter a website URL for detection.
- Analyze URL-related features.
- Predict whether a website is legitimate or phishing.
- Display prediction results through an interactive interface.
- Easy-to-use Streamlit dashboard.

## Project Structure

Fake-Website-Detection/
│
├── fake_website_detector_app.py
├── model/
│   └── trained_model.pkl
├── dataset/
│   └── phishing_dataset.csv
├── requirements.txt
├── .gitignore
└── README.md

Note: Update the filenames above to match your actual project structure.

## Installation and Setup

### 1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to Project Folder

cd Fake-Website-Detection

### 3. Install Dependencies

pip install -r requirements.txt

### 4. Run the Application

streamlit run fake_website_detector_app.py

## Real-World Applications

- Detecting potentially fraudulent websites.
- Supporting cybersecurity awareness.
- Identifying suspicious website URLs.
- Helping users avoid phishing-related threats.
- Demonstrating Machine Learning applications in online security.

Note: This system provides predictions based on trained model features and should not be treated as a guarantee that a website is safe.

## Future Improvements

- Integrate real-time website analysis.
- Improve detection performance using advanced ML algorithms.
- Add additional URL and domain-based security features.
- Integrate threat intelligence APIs.
- Develop browser extension support for phishing alerts.
- Improve the web application's user experience.

## Author

Harshal P. Meshram

B.Tech - Artificial Intelligence and Data Science

GitHub: https://github.com/harshalmeshram200-cell

LinkedIn: https://www.linkedin.com/in/harshal-meshram-993394348/

---

If you find this project useful, feel free to star the repository!
