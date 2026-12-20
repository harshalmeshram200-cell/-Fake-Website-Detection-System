
import pandas as pd

# Load the phishing website dataset
df = pd.read_csv("PhiUSIIL_Phishing_URL_Dataset.csv")

# Display the first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Display dataset size
print("\nDataset shape:")
print(df.shape)

# Display all column names
print("\nColumn names:")
print(df.columns.tolist())

# Display missing values
print("\nMissing values:")
print(df.isnull().sum().sum())

print("\n Dataset information :")
df.info()
print("\n Last 10 column names : ")
print(df.columns[-10:].tolist())


# Check target label distribution
print("\nLabel distribution:")
print(df["label"].value_counts())

# Check label percentages
print("\nLabel percentages:")
print(df["label"].value_counts(normalize=True) * 100)

# Check duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Display sample URLs and labels
print("\nSample URLs and labels:")
print(df[["URL", "label"]].head(10))



import pandas as pd

df = pd.read_csv("PhiUSIIL_Phishing_URL_Dataset.csv")

# Separate the target column
y = df["label"]

# Check target meanings and counts
print("Label meaning:")
print("1 = Legitimate")
print("0 = Phishing")+-

print("\nTarget distribution:")
print(y.value_counts())

# Inspect feature types
print("\nData types:")
print(df.dtypes.value_counts())

# Check important columns
print("\nSelected columns:")
print(df[["URL", "Domain", "URLLength", "IsHTTPS", "label"]].head())

# Check unique target values
print("\nUnique labels:", sorted(y.unique()))
0-=-=-[]