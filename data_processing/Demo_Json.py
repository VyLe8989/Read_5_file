import pandas as pd
#Đọc dữ liệu json
df = pd.read_json("../datasets/SalesTransactions/SalesTransactions.json",encoding='utf-8', dtype='unicode')
print(df)
