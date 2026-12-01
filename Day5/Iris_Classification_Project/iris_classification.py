
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

output_dir = Path(__file__).resolve().parent

# 1. Load and explore the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

df = pd.DataFrame(X, columns=iris.feature_names)
df["Species"] = iris.target_names[y]

print("Iris Flower Dataset:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nFlower Species:")
print(iris.target_names)

print("\nDataset Shape:", df.shape)

# 2. Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# 3. Train the Logistic Regression model
logistic_model = LogisticRegression(max_iter=200)
logistic_model.fit(X_train, y_train)

print("\nLogistic Regression Training Completed!")

# 4. Predict flower species and display sample predictions
y_pred = logistic_model.predict(X_test)

results = pd.DataFrame({
    "Actual Species": iris.target_names[y_test],
    "Logistic Regression": iris.target_names[y_pred]
})

print("\nSample Predictions:")
print(results.head(10))

# 5. Display Logistic Regression evaluation metrics
logistic_metrics = {
    "Accuracy": accuracy_score(y_test, y_pred),
    "Precision": precision_score(y_test, y_pred, average="weighted"),
    "Recall": recall_score(y_test, y_pred, average="weighted"),
    "F1-Score": f1_score(y_test, y_pred, average="weighted")
}

print("\nLogistic Regression Evaluation:")
for metric, score in logistic_metrics.items():
    print(f"{metric}: {score:.4f}")

# 6. Generate and display Logistic Regression Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))
plt.imshow(cm, cmap="Blues")
plt.colorbar()

plt.xticks(range(3), iris.target_names)
plt.yticks(range(3), iris.target_names)

for i in range(3):
    for j in range(3):
        plt.text(j, i, cm[i, j], ha="center", va="center")

plt.xlabel("Predicted Species")
plt.ylabel("Actual Species")
plt.title("Logistic Regression Confusion Matrix")
plt.tight_layout()
plt.savefig(output_dir / "Iris_Confusion_Matrix.png")
plt.show()

# 7. Train and evaluate the Decision Tree model
tree_model = DecisionTreeClassifier(random_state=42)
tree_model.fit(X_train, y_train)

tree_pred = tree_model.predict(X_test)

results["Decision Tree"] = iris.target_names[tree_pred]

tree_metrics = {
    "Accuracy": accuracy_score(y_test, tree_pred),
    "Precision": precision_score(y_test, tree_pred, average="weighted"),
    "Recall": recall_score(y_test, tree_pred, average="weighted"),
    "F1-Score": f1_score(y_test, tree_pred, average="weighted")
}

print("\nDecision Tree Training Completed!")

print("\nDecision Tree Evaluation:")
for metric, score in tree_metrics.items():
    print(f"{metric}: {score:.4f}")

# 8. Generate and display Decision Tree Confusion Matrix
tree_cm = confusion_matrix(y_test, tree_pred)

plt.figure(figsize=(7, 5))
plt.imshow(tree_cm, cmap="Greens")
plt.colorbar()

plt.xticks(range(3), iris.target_names)
plt.yticks(range(3), iris.target_names)

for i in range(3):
    for j in range(3):
        plt.text(j, i, tree_cm[i, j], ha="center", va="center")

plt.xlabel("Predicted Species")
plt.ylabel("Actual Species")
plt.title("Decision Tree Confusion Matrix")
plt.tight_layout()
plt.savefig(output_dir / "Decision_Tree_Confusion_Matrix.png")
plt.show()

# 9. Compare both models and display final predictions
comparison = pd.DataFrame({
    "Metric": list(logistic_metrics.keys()),
    "Logistic Regression": list(logistic_metrics.values()),
    "Decision Tree": list(tree_metrics.values())
})

print("\nModel Performance Comparison:")
print(comparison.to_string(index=False, float_format=lambda x: f"{x:.4f}"))

print("\nActual vs Both Model Predictions:")
print(results.head(10).to_string(index=False))

if logistic_metrics["Accuracy"] > tree_metrics["Accuracy"]:
    print("\nBetter Model: Logistic Regression")
elif tree_metrics["Accuracy"] > logistic_metrics["Accuracy"]:
    print("\nBetter Model: Decision Tree")
else:
    print("\nBoth Models have the Same Accuracy.")
