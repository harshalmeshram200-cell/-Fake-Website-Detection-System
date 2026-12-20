import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Step 1: Load dataset
df = pd.read_csv("PhiUSIIL_Phishing_URL_Dataset.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Step 2: Select numerical features
X = df.select_dtypes(include=["int64", "float64"]).drop(
    columns=["label"]
)

# Step 3: Select target column
y = df["label"]

print("Features selected:", X.shape[1])

# Step 4: Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training rows:", X_train.shape[0])
print("Testing rows:", X_test.shape[0])

# Step 5: Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# Step 6: Train the model
print("\nTraining model...")
model.fit(X_train, y_train)

# Step 7: Predict test data
y_pred = model.predict(X_test)

# Step 8: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        target_names=["Phishing", "Legitimate"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

# Step 9: Save the model and feature names
joblib.dump(
    {
        "model": model,
        "features": X.columns.tolist()
    },
    "phishing_model.pkl"
)

print("\nModel saved successfully!")
