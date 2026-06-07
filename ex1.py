name = input("Nhập họ tên nhân viên: ")
work_hours = float(input("Nhập số giờ làm việc: "))
salary_per_hour = float(input("Nhập mức lương theo giờ: "))

total_salary = work_hours * salary_per_hour
print(f"Tổng lương tháng của nhân viên {name} là: {total_salary:.2f} VND")