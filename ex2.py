score = float(input("Nhập điểm của học sinh: "))

if score >= 8:
    print("Học sinh đạt loại giỏi.")
elif score >= 6.5:
    print("Học sinh đạt loại khá.")
elif score >= 5.0:
    print("Học sinh đạt loại trung bình.")
else:
    print("Học sinh đạt loại yếu.")