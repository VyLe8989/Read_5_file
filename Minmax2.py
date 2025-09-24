# Đầu vào là 1 df, đầu ra top 3 sản phẩm bán ra có giá trị lơn nhất.
import pandas as pd
def top_3_products_by_revenue(df):
    # Tính tổng doanh thu từng sản phẩm
    product_revenue = df.groupby('ProductID').apply(
        lambda x: (x['UnitPrice'] * x['Quantity'] * (1 - x['Discount'])).sum()
    )
    # Sắp xếp giảm dần theo doanh thu
    top_products = product_revenue.sort_values(ascending=False).head(3)
    # Trả về danh sách ProductID
    return top_products.index.tolist()

df = pd.read_csv("datasets/SalesTransactions/SalesTransactions.csv")

result = top_3_products_by_revenue(df)
print("Top 3 sản phẩm có trị giá bán ra cao nhất là:", result)