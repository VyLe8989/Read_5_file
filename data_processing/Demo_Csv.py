import pandas as pd
# Đọc dữ liệu csv
df = pd.read_csv("../datasets/SalesTransactions/SalesTransactions.csv",encoding='utf-8', dtype='unicode',low_memory=False)
print(df)