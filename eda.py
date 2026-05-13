import pandas as pd

df = pd.read_csv("Depression Professional Dataset.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())