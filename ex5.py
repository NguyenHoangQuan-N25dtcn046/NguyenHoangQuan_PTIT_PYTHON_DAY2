n = int(input("Nhập một số nguyên: "))
count = 0
for i in range(1, n+1):
    if i % 3 == 0:
        count += 1
print(f"Số lượng số chia hết cho 3 từ 1 đến {n} là: {count}")