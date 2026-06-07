account_balance = 10000000
withdrawal_amount = float(input("Nhập số tiền muốn rút: "))
if withdrawal_amount <= account_balance and withdrawal_amount % 50000 == 0:
    account_balance -= withdrawal_amount
    print("Rút tiền thành công.")
    print(f"Số tiền còn lại trong tài khoản: {account_balance}")
else:
    print("Không hợp lệ.")