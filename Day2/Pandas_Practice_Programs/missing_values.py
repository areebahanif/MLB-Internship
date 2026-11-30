
import pandas as pd

df = pd.read_csv("/content/drive/MyDrive/Day2/Pandas_Practice_Programs/students.csv")

print("Missing Values in Each Column:")
print(df.isnull().sum())
