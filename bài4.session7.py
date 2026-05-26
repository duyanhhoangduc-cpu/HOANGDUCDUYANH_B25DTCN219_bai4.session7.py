form_count = int(input("Nhập số lượng phiếu đăng ký: "))

if form_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:

    for form in range(1, form_count + 1):

        raw_data = input("\nNhập thông tin đăng ký: ")

        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()

        student_code = parts[2].strip().upper()

        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = (
            student_code +
            "_" +
            course_name.replace(" ", "-").upper()
        )
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)

# Chương trình tách dữ liệu bằng dấu | rồi chuẩn hóa từng phần riêng
# strip() dùng để xóa khoảng trắng dư ở hai đầu chuỗi
# title() giúp họ tên và khóa học hiển thị đúng format
# upper() chuẩn hóa mã học viên để đồng bộ dữ liệu
# lower() giúp email đúng chuẩn lưu trữ hệ thống
# Chương trình kiểm tra đủ 4 phần dữ liệu, email hợp lệ và mã học viên đúng độ dài trước khi lưu
# Mã xác nhận được tạo bằng cách ghép mã học viên với tên khóa học đã chuẩn hóa