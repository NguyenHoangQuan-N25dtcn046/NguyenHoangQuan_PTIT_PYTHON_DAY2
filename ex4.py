n = int(input("Nhập một số nguyên: "))
sum = 0

for i in range(1, n + 1):
    sum += i
print(f"Tổng các số nguyên từ 1 đến {n} là: {sum}")