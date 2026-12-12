
products = [
    {"name": "Laptop", "price": 30000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500},
    {"name": "Monitor", "price": 10000}
]

products.sort(key=lambda x: x["price"])

print(products)
