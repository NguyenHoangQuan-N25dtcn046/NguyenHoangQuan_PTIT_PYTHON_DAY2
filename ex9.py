total_price = 0
discount = 0

print("""
Menu:        Giá đồ uống
1. Cà phê      25000
2. Trà sữa     35000
3. Nước cam    30000
""")
choice = input("Chọn đồ uống (1-3): ")
amount = int(input("Nhập số lượng: "))
match choice:
    case "1":
        total_price += 25000 * amount
    case "2":
        total_price += 35000 * amount
    case "3":
        total_price += 30000 * amount
    case _:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
if total_price > 100000:
    discount = total_price * 0.1

final_price = total_price - discount
print(f"Tổng tiền: {total_price} VND")
print(f"Tổng tiền sau khi giảm giá: {final_price} VND")