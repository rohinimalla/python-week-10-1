import os
os.chdir(r"C:\Users\LENOVO\Downloads\24331A05G7\week-10")
print(os.getcwd())


import pandas as pd


df = pd.read_csv('student_performance_dataset.csv')
print(df)


print("The data inside the head is: ")
print(df.head())


print("The data inside the tail is: ")
print(df.tail())


print("The data inside the info is: ")
print(df.info())


print("The data inside the describe is: ")
print(df.describe())
