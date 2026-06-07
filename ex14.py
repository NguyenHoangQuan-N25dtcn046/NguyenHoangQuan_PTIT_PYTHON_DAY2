kilometer_traveled = float(input("Nhập số km khách đi: "))
total_price = 0
if kilometer_traveled <= 1:
    total_price = 15000
elif kilometer_traveled <= 10:
    total_price = 15000 + (kilometer_traveled - 1) * 12000
else:
    total_price = 15000 + 9 * 12000 + (kilometer_traveled - 10) * 10000

print("Tổng tiền phải trả là:", total_price)