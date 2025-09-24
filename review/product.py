class Product:
    def __init__(self,id=None, name=None, quantity=None, price=None):
        self.id = id
        self.name = name
        self.quantity = quantity
        self.price = price
    def __str__(self):
        return f"{self.id}\t{self.name}\t{self.quantity}\t{self.price}"


#__str__tự động tương tác khi xuất ra màn hình giao diện
