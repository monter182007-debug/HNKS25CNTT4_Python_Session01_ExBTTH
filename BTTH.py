total_employee = int(input("Nhap so luong nhan vien: "))
for i in range(total_employee):
    while True:
         full_name=input(f"Nhap vao ten nhan vien thu {i+1}: ").strip()
         if full_name != "":
            break
         print("Ten ko duoc de trong!")
    day_of_work = int(input("Nhap vao so ngay lam: "))
    if day_of_work < 0 or day_of_work > 22:
        print("Dữ liệu không hợp lệ")
        continue
    if day_of_work == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
    print(f"{full_name}",end=":")
    for j in range(day_of_work):
        print("*",end="")
    print()
    if day_of_work >=18:
        print("Làm việc chăm chỉ")
    elif day_of_work < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")