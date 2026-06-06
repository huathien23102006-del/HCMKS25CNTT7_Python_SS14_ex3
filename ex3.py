# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output cho từng hàm
# Hàm display_menu()

# Chức năng: Hiển thị menu.

# Input: Không có.

# Output: Không trả về giá trị (None).

# Hàm display_students(student_list)

# Chức năng: Hiển thị danh sách học viên.

# Input:

# student_list (list)

# Output:

# None

# Chỉ in dữ liệu ra màn hình.

# Hàm validate_score(score_input)

# Chức năng: Kiểm tra điểm hợp lệ.

# Input:

# score_input (str)

# Output:

# True  -> hợp lệ
# False -> không hợp lệ

# Điều kiện:

# Là số
# Từ 0 đến 10
# Hàm find_student_by_id(student_list, student_id)

# Chức năng: Tìm học viên theo mã.

# Input:

# student_list (list)
# student_id (str)

# Output:

# index (int) nếu tìm thấy
# -1 nếu không tìm thấy

# Ví dụ:

# find_student_by_id(students, "RA001")

# Kết quả:

# 0
# Hàm input_score(message)

# Chức năng: Nhập điểm và kiểm tra hợp lệ.

# Input:

# message (str)

# Output:

# float

# Ví dụ:

# 8.5
# Hàm add_student(student_list)

# Chức năng: Thêm học viên mới.

# Input:

# student_list (list)

# Output:

# None

# Tác động trực tiếp lên danh sách.

# Hàm update_score(student_list)

# Chức năng: Cập nhật điểm.

# Input:

# student_list (list)

# Output:

# None
# Hàm get_rank(average_score)

# Chức năng: Xếp loại học lực.

# Input:

# average_score (float)

# Output:

# str

# Ví dụ:

# "Giỏi"
# "Khá"
# "Trung bình"
# "Yếu"
# Hàm evaluate_students(student_list)

# Chức năng: Tính ĐTB và xếp loại.

# Input:

# student_list (list)

# Output:

# None
# 2. Vì sao nên tách thành nhiều hàm?
# Dễ đọc

# Thay vì:

# while True:
#     ...
#     ...
#     ...
#     ...
#     ...
#     ...

# hàng trăm dòng liên tục.

# Ta có:

# display_students()
# add_student()
# update_score()
# evaluate_students()

# Nhìn tên hàm là biết chức năng.

# Dễ bảo trì

# Nếu phát hiện lỗi tính xếp loại:

# Chỉ cần sửa:

# get_rank()

# Không phải tìm trong cả file.

# Tái sử dụng

# Ví dụ:

# validate_score()

# được dùng cho:

# Thêm học viên
# Cập nhật điểm

# Không cần viết lại nhiều lần.

# Dễ kiểm thử (Testing)

# Có thể kiểm tra riêng:

# validate_score("9")
# validate_score("11")
# validate_score("-2")

# mà không cần chạy toàn bộ chương trình.

# =========================
# DỮ LIỆU BAN ĐẦU
# =========================

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


# =========================
# HÀM HIỂN THỊ MENU
# =========================

def display_menu():
    """Hiển thị menu chính"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")


# =========================
# HÀM KIỂM TRA ĐIỂM
# =========================

def validate_score(score_input):
    """
    Kiểm tra điểm hợp lệ hay không.
    Trả về True hoặc False.
    """
    try:
        score = float(score_input)
        return 0 <= score <= 10
    except ValueError:
        return False


# =========================
# HÀM NHẬP ĐIỂM
# =========================

def input_score(message):
    """
    Nhập điểm và bắt nhập lại
    nếu không hợp lệ.
    """
    while True:
        score_input = input(message)

        if validate_score(score_input):
            return float(score_input)

        print("Điểm không hợp lệ, phải là số từ 0 đến 10.")


# =========================
# HÀM TÌM HỌC VIÊN
# =========================

def find_student_by_id(student_list, student_id):
    """
    Tìm học viên theo mã.
    Trả về index nếu tìm thấy.
    Trả về -1 nếu không tìm thấy.
    """
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index

    return -1


# =========================
# HIỂN THỊ DANH SÁCH
# =========================

def display_students(student_list):
    """Hiển thị danh sách học viên"""

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    print("\n===== DANH SÁCH HỌC VIÊN =====")

    for i, student in enumerate(student_list, start=1):
        print(
            f"{i}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


# =========================
# THÊM HỌC VIÊN
# =========================

def add_student(student_list):
    """Thêm học viên mới"""

    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()

        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip()

        if name:
            name = name.title()
            break

        print("Tên học viên không được để trống!")

    math_score = input_score("Nhập điểm Toán: ")
    english_score = input_score("Nhập điểm Anh: ")

    student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }

    student_list.append(student)

    print("Thêm học viên thành công!")


# =========================
# CẬP NHẬT ĐIỂM
# =========================

def update_score(student_list):
    """Cập nhật điểm học viên"""

    student_id = input(
        "Nhập mã học viên cần cập nhật: "
    ).strip().upper()

    index = find_student_by_id(
        student_list,
        student_id
    )

    if index == -1:
        print(
            f"Không tìm thấy học viên mang mã {student_id}!"
        )
        return

    math_score = input_score("Nhập điểm Toán mới: ")
    english_score = input_score("Nhập điểm Anh mới: ")

    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score

    print("Cập nhật điểm thành công!")


# =========================
# XẾP LOẠI HỌC LỰC
# =========================

def get_rank(average_score):
    """
    Trả về xếp loại học lực.
    """

    if average_score >= 8:
        return "Giỏi"

    if average_score >= 6.5:
        return "Khá"

    if average_score >= 5:
        return "Trung bình"

    return "Yếu"


# =========================
# ĐÁNH GIÁ HỌC LỰC
# =========================

def evaluate_students(student_list):
    """Hiển thị học lực toàn bộ học viên"""

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    print("\n===== ĐÁNH GIÁ HỌC LỰC =====")

    for student in student_list:
        average = (
            student["math_score"]
            + student["english_score"]
        ) / 2

        rank = get_rank(average)

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {rank}"
        )


# =========================
# CHƯƠNG TRÌNH CHÍNH
# =========================

while True:
    display_menu()

    choice = input("Chọn chức năng: ").strip()

    match choice:
        case "1":
            display_students(students)

        case "2":
            add_student(students)

        case "3":
            update_score(students)

        case "4":
            evaluate_students(students)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )