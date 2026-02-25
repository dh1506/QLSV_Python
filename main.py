from student import Student
from student_manager import StudentManager


def input_student():
    try:
        student_id = input("Nhập ID: ").strip()
        name = input("Nhập tên: ").strip()
        age = int(input("Nhập tuổi: "))
        score = float(input("Nhập điểm: "))

        if age <= 0 or score < 0 or score > 10:
            raise ValueError

        return Student(student_id, name, age, score)

    except ValueError:
        print("Dữ liệu không hợp lệ.")
        return None


def main():
    manager = StudentManager()

    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Thêm sinh viên")
        print("2. Hiển thị danh sách")
        print("3. Tìm sinh viên")
        print("4. Cập nhật sinh viên")
        print("5. Xóa sinh viên")
        print("0. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            stu = input_student()
            if stu:
                manager.add_student(stu)

        elif choice == "2":
            manager.show_students()

        elif choice == "3":
            sid = input("Nhập ID: ")
            stu = manager.find_student(sid)
            if stu:
                print(f"ID: {stu.student_id} | Tên: {stu.name} | Tuổi: {stu.age} | Điểm: {stu.score}")
            else:
                print("Không tìm thấy.")

        elif choice == "4":
            sid = input("Nhập ID: ")
            name = input("Tên mới (Enter bỏ qua): ")
            age_input = input("Tuổi mới (Enter bỏ qua): ")
            score_input = input("Điểm mới (Enter bỏ qua): ")

            age = int(age_input) if age_input else None
            score = float(score_input) if score_input else None

            manager.update_student(sid, name or None, age, score)

        elif choice == "5":
            sid = input("Nhập ID: ")
            manager.delete_student(sid)

        elif choice == "0":
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()