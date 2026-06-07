price = float(input("Nhập giá sản phẩm: "))
amount = int(input("Nhập số lượng sản phẩm: "))
discount = 0
if price * amount > 500000:
    discount = 0.1
total_price = price * amount * (1 - discount)
print(f"Tổng giá: {price * amount:.2f} VND")
print(f"Tổng giá sau giảm giá: {total_price:.2f} VND")