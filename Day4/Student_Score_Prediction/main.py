
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Load Dataset
project_path = Path(__file__).resolve().parent.parent

file_path = project_path / "Data_Preprocessing" / "student_performance.csv"

df = pd.read_csv(file_path)

print("Student Performance Dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# 2. Create Average_Score
df["Average_Score"] = df[
    ["Math", "Science", "English"]
].mean(axis=1)

# 3. Select Features and Target
features = [
    "Age",
    "Gender",
    "Study_Hours",
    "Attendance",
    "Previous_Score",
    "Parent_Education",
    "Internet_Access"
]

X = df[features]
y = df["Average_Score"]
names = df["Name"]

# 4. Train-Test Split
X_train, X_test, y_train, y_test, name_train, name_test = train_test_split(
    X,
    y,
    names,
    test_size=0.20,
    random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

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

# 6. Preprocess Numerical Features
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# 7. Preprocess Categorical Features
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 8. Combine Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

# 9. Build Linear Regression Model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

# 10. Train Model
model.fit(X_train, y_train)

print("\nModel Trained Successfully!")

# 11. Make Predictions
y_pred = model.predict(X_test)

# 12. Compare Actual and Predicted Scores
comparison = pd.DataFrame({
    "Student Name": name_test.values,
    "Actual Score": y_test.values.round(2),
    "Predicted Score": y_pred.round(2)
})

print("\nActual vs Predicted Scores:")
print(comparison.to_string(index=False))

# 13. Calculate Evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation Metrics:")
print("Mean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("R2 Score:", round(r2, 4))

# 14. Create Graph Folder
graph_path = project_path / "Graphs"
graph_path.mkdir(exist_ok=True)

# 15. Visualize Actual vs Predicted Scores
plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    linestyle="--"
)

plt.xlabel("Actual Scores")
plt.ylabel("Predicted Scores")
plt.title("Actual vs Predicted Student Scores")

plt.tight_layout()

plt.savefig(graph_path / "actual_vs_predicted.png")

plt.show()

print("\nGraph Saved Successfully!")

print("\nStudent Score Prediction System Completed!")
