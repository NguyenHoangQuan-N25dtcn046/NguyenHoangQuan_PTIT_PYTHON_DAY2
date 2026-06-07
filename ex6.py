Username = "admin"
Password = 123456

while True:
    count = 0
    if count == 3:
        print("Bạn đã nhập sai quá 3 lần.")
        break
    input_username = input("Nhập tên đăng nhập: ")
    input_password = int(input("Nhập mật khẩu: "))
    if input_username == Username and input_password == Password:
        print("Đăng nhập thành công.")
        break
    else:
        print("Tên đăng nhập hoặc mật khẩu không đúng.")
        count += 1