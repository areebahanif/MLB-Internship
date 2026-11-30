
import pandas as pd

data = {
    "Name": ["Areeba", "Ali", "Sara", "Ahmed", "Zara",
             "Usman", "Hina", "Hamza", "Fatima", "Bilal"],
    "Age": [22, 21, 23, 20, 22, 24, 21, 23, 20, 22],
    "Math": [85, 70, 95, 60, 90, 75, 88, 65, 92, 80],
    "Science": [90, 75, 88, 65, 92, 80, 85, 70, 95, 78],
    "English": [88, 80, 92, 70, 85, 78, 90, 75, 87, 82]
}

df = pd.DataFrame(data)

df.to_csv(
    "/content/drive/MyDrive/Day2/Pandas_Practice_Programs/students.csv",
    index=False
)
