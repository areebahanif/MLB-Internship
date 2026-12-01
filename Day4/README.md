
# Day 4 - Data Preprocessing and Machine Learning

## 1. Overview

On Day 4, I learned about Data Preprocessing and Machine Learning using Python and Scikit-learn. I worked with the student_performance.csv dataset and built a Linear Regression model to predict students' Average_Score.

## 2. What I Learned About Data Preprocessing

- Learned how to load datasets using Pandas.
- Checked missing values in the dataset.
- Handled missing values using SimpleImputer.
- Encoded categorical columns using One-Hot Encoding.
- Created a new column named Average_Score.
- Selected Features (X) and Target (y).
- Applied Feature Scaling using StandardScaler.
- Learned how to prepare data for Machine Learning.

## 3. Importance of Train-Test Split

Train-Test Split divides the dataset into two parts:

- Training Data: 80% (160 students)
- Testing Data: 20% (40 students)

Training data is used to train the model, while testing data is used to evaluate its performance on unseen data.

This helps check how well the model performs on new data and reduces the risk of overfitting.

## 4. Machine Learning Model

I built a Linear Regression model using Scikit-learn to predict students' Average_Score.

The model used the following features:

- Age
- Gender
- Study_Hours
- Attendance
- Previous_Score
- Parent_Education
- Internet_Access

The model was trained using 80% of the dataset and tested using the remaining 20%.

## 5. Evaluation Metrics Used

I used three evaluation metrics:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted scores.
- **Mean Squared Error (MSE):** Measures the average squared prediction error.
- **R² Score:** Measures how much variation in student scores is explained by the model.

## 6. Model Performance

The model produced the following results:
MAE = 5.97 
MSE = 75.10 
R² Score = 0.1108 

## 7. Key Observations

- The model's average prediction error was approximately 5.97 marks.
- The MSE was 75.10.
- The R² Score was 0.1108, meaning the model explains approximately 11.08% of the variation in student scores.
- The model showed limited predictive performance.
- Additional data and better features may help improve prediction accuracy.

## 8. Visualization

Created a scatter plot to compare Actual vs Predicted student scores.

The graph helps visualize how close the predicted scores are to the actual scores.

## 9. Tools and Libraries Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## 10. Conclusion

Day 4 helped me understand the complete Machine Learning workflow, including data preprocessing, categorical encoding, feature scaling, train-test splitting, Linear Regression, predictions, and model evaluation.
