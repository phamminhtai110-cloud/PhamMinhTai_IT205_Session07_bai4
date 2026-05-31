n = int(input("Nhập số lượng phiếu đăng ký: "))

if n <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(n):
        data = input("Nhập phiếu đăng ký: ").strip()

        parts = data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = f"{student_code}_{course.upper().replace(' ', '-')}"

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", name)
        print("Khóa học:", course)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)