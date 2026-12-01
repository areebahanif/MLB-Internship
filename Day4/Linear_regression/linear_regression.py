
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Load Dataset
df = pd.read_csv("Data_Preprocessing/student_performance.csv")

print("Dataset Loaded Successfully!")
print(df.head())

# Create Average_Score
df["Average_Score"] = df[
    ["Math", "Science", "English"]
].mean(axis=1)

# Select Features and Target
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
names = df["Name"]

# Train-Test Split
X_train, X_test, y_train, y_test, name_train, name_test = train_test_split(
    X,
    y,
    names,
    test_size=0.20,
    random_state=42
)

# Identify Numerical and Categorical Columns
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

# Numerical Preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical Preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# Build Linear Regression Model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

# Train Model
model.fit(X_train, y_train)

print("\nLinear Regression Model Trained Successfully!")

# Make Predictions
y_pred = model.predict(X_test)

# Compare Actual vs Predicted
comparison = pd.DataFrame({
    "Student Name": name_test.values,
    "Actual Score": y_test.values.round(2),
    "Predicted Score": y_pred.round(2)
})

print("\nActual vs Predicted Scores:")
print(comparison.to_string(index=False))

# Calculate Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation Results:")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("R2 Score:", round(r2, 4))

print("\nLinear Regression Task Completed Successfully!")
