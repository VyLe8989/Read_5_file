import pdx
from bs4 import BeautifulSoup
import pandas_read_xml as pdx
# Đọc dữ liệu XML - BeautifulSoup
with open("../datasets/SalesTransactions/SalesTransactions.xml","r",encoding="utf-8") as f:
    data = f.read()
bs_data = BeautifulSoup(data,"xml")
UelSample = bs_data.find_all("UelSample")
print(UelSample)

# Đọc dữ liệu XML - Pandas XML
df = pdx.read_xml("../datasets/SalesTransactions/SalesTransactions.xml", ['UelSample', 'SalesItem'])
print(df)
print(df.iloc[0])
data = df.iloc[0]

print(data[0])
print(data[1])
print(data[1]["OrderID"])