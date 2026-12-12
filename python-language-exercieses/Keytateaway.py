
# اطلاعات کالاهای انبار
inventory = {
    101: {"name": "Laptop", "price": 30000000, "quantity": 5},
    102: {"name": "Mouse", "price": 500000, "quantity": 3},
    103: {"name": "Keyboard", "price": 1500000, "quantity": 10},
    104: {"name": "Monitor", "price": 10000000, "quantity": 2}
}

# نمایش کالاها
def show_products():
    for code, product in inventory.items():
        print(code, product)

# ثبت فروش کالا
def sell_product(code, amount):
    if code in inventory:
        if inventory[code]["quantity"] >= amount:
            inventory[code]["quantity"] -= amount
            print("فروش با موفقیت ثبت شد")
        else:
            print("موجودی کافی نیست")
    else:
        print("کالا پیدا نشد")

# گزارش کالاهای رو به اتمام
def low_stock():
    print("کالاهای رو به اتمام:")

    for code, product in inventory.items():
        if product["quantity"] <= 3:
            print(product["name"], product["quantity"])

# محاسبه ارزش کل انبار
def total_value():
    total = 0

    for product in inventory.values():
        total += product["price"] * product["quantity"]

    print("ارزش کل انبار:", total, "ریال")


# اجرای برنامه
show_products()

sell_product(101, 2)

low_stock()

total_value()
