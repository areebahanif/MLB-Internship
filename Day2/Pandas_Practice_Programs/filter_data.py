
import pandas as pd

df = pd.read_csv("/content/drive/MyDrive/Day2/Pandas_Practice_Programs/students.csv")

filtered_data = df[df["Math"] > 80]

print("Students scoring more than 80 marks in Math:")
print(filtered_data)
