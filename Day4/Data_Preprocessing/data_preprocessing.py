
# ==========================================
# DAY 4 - DATA PREPROCESSING
# ==========================================

# Import Libraries
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

# 1. Load Dataset
df = pd.read_csv("Data_Preprocessing/student_performance.csv")

print("Original Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# 2. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Create Average_Score
df["Average_Score"] = df[
    ["Math", "Science", "English"]
].mean(axis=1)

print("\nAverage Score Created:")
print(df[["Name", "Average_Score"]].head())

# 4. Select Features (X) and Target (y)
X = df[
    [
        "Age",
        "Gender",
        "Study_Hours",
        "Attendance",
        "Previous_Score",
        "Parent_Education",
        "Internet_Access"
    ]
]

y = df["Average_Score"]

# 5. Identify Numerical and Categorical Columns
numeric_features = [
    "Age",
    "Study_Hours",
    "Attendance",
    "Previous_Score"
]

categorical_features = [
    "Gender",
    "Parent_Education",
    "Internet_Access"
]

# 6. Train-Test Split (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# 7. Numerical Preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# 8. Categorical Preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 9. Combine Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# 10. Apply Preprocessing
X_train_scaled = preprocessor.fit_transform(X_train)

X_test_scaled = preprocessor.transform(X_test)

# 11. Display Final Results
print("\nPreprocessing Completed Successfully!")

print("Final Training Shape:", X_train_scaled.shape)
print("Final Testing Shape:", X_test_scaled.shape)

print("\nEncoded Feature Names:")
print(preprocessor.get_feature_names_out())

print("\nDay 4 Data Preprocessing Completed!")
