secret_num = 7

while True:
    guess = int(input("Nhập số bạn đoán: "))
    if guess == secret_num:
        print("Chúc mừng bạn đã đoán đúng")
        break
    elif guess < secret_num:
        print("Số bạn đoán thấp hơn.")
    else:
        print("Số bạn đoán cao hơn.")