import pandas as pd

df = pd.read_csv("departments.csv")

distinct_ids = df["DEPARTMENT_ID"].unique()
print(distinct_ids)
