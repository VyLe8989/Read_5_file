import pandas as pd

# Đọc dữ liệu txt
df = pd.read_csv("../datasets/SalesTransactions/SalesTransactions.txt",encoding='utf-8', dtype='unicode',sep="\t")
print(df)


