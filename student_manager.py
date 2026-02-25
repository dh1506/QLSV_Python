from student import Student
from file_handler import load_from_file, save_to_file

class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_students()

    def load_students(self):
        data = load_from_file(self.filename)
        self.students = [Student(**stu) for stu in data]

    def save_students(self):
        data = [stu.to_dict() for stu in self.students]
        save_to_file(self.filename, data)

    def add_student(self, student):
        if any(stu.student_id == student.student_id for stu in self.students):
            print("ID đã tồn tại!")
            return
        self.students.append(student)
        self.save_students()
        print("Thêm thành công.")

    def show_students(self):
        if not self.students:
            print("Danh sách trống.")
            return

        for stu in self.students:
            print(f"ID: {stu.student_id} | Tên: {stu.name} | Tuổi: {stu.age} | Điểm: {stu.score}")

    def find_student(self, student_id):
        return next((stu for stu in self.students if stu.student_id == student_id), None)

    def delete_student(self, student_id):
        stu = self.find_student(student_id)
        if stu:
            self.students.remove(stu)
            self.save_students()
            print("Xóa thành công.")
        else:
            print("Không tìm thấy.")

    def update_student(self, student_id, name=None, age=None, score=None):
        stu = self.find_student(student_id)
        if not stu:
            print("Không tìm thấy.")
            return

        if name:
            stu.name = name
        if age:
            stu.age = age
        if score:
            stu.score = score

        self.save_students()
        print("Cập nhật thành công.")