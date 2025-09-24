from review.product import Product

p1 = Product(100,"Thuốc Lào",4,20,)
print(p1)
p2 = Product(200, "Thuốc trị hôi ách", 5, 30)
print(p2)
p1=p2
print("Thông tin của p1=")
print(p1)
p1.name = "Thuốc tăng tụ trọng"
print("Thông tin của p2=")
print(p2)