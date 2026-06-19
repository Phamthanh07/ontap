class Student:
    def __init__(self, student_id, name, theory_score, practice_score, project_score):
        self.id = student_id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.project_score = project_score

        self.final_score = 0
        self.academic_rank = ""

        self.calculate_final_score()
        self.classify_academic_rank()

    def calculate_final_score(self):
        self.final_score = (
            self.theory_score * 0.2
            + self.practice_score * 0.3
            + self.project_score * 0.5
        )

    def classify_academic_rank(self):
        if self.final_score < 5:
            self.academic_rank = "Yeu"
        elif self.final_score < 7:
            self.academic_rank = "Trung binh"
        elif self.final_score < 8.5:
            self.academic_rank = "Kha"
        else:
            self.academic_rank = "Gioi"


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Nhap ma sinh vien: ").strip()

        if student_id == "":
            print("Ma sinh vien khong duoc de trong!")
            return

        for student in self.students:
            if student.id == student_id:
                print("Ma sinh vien da ton tai!")
                return

        name = input("Nhap ho ten: ").strip()

        if name == "":
            print("Ho ten khong duoc de trong!")
            return

        try:
            theory = float(input("Nhap diem ly thuyet: "))
            practice = float(input("Nhap diem thuc hanh: "))
            project = float(input("Nhap diem do an: "))
        except ValueError:
            print("Diem phai la so!")
            return

        if not (0 <= theory <= 10):
            print("Diem ly thuyet khong hop le!")
            return

        if not (0 <= practice <= 10):
            print("Diem thuc hanh khong hop le!")
            return

        if not (0 <= project <= 10):
            print("Diem do an khong hop le!")
            return

        student = Student(
            student_id,
            name,
            theory,
            practice,
            project
        )

        self.students.append(student)
        print("Them sinh vien thanh cong!")

    def show_all(self):
        if len(self.students) == 0:
            print("Danh sach sinh vien rong!")
            return

        print("-" * 100)

        print(
            f"{'Ma SV':<10}"
            f"{'Ho Ten':<25}"
            f"{'LT':<10}"
            f"{'TH':<10}"
            f"{'DA':<10}"
            f"{'Tong Ket':<15}"
            f"{'Hoc Luc':<15}"
        )

        print("-" * 100)

        for student in self.students:
            print(
                f"{student.id:<10}"
                f"{student.name:<25}"
                f"{student.theory_score:<10}"
                f"{student.practice_score:<10}"
                f"{student.project_score:<10}"
                f"{student.final_score:<15.2f}"
                f"{student.academic_rank:<15}"
            )

    def update_student(self):
        student_id = input("Nhap ma sinh vien can cap nhat: ").strip()

        for student in self.students:
            if student.id == student_id:

                try:
                    theory = float(input("Nhap diem ly thuyet moi: "))
                    practice = float(input("Nhap diem thuc hanh moi: "))
                    project = float(input("Nhap diem do an moi: "))
                except ValueError:
                    print("Diem phai la so!")
                    return

                if not (0 <= theory <= 10):
                    print("Diem ly thuyet khong hop le!")
                    return

                if not (0 <= practice <= 10):
                    print("Diem thuc hanh khong hop le!")
                    return

                if not (0 <= project <= 10):
                    print("Diem do an khong hop le!")
                    return

                student.theory_score = theory
                student.practice_score = practice
                student.project_score = project

                student.calculate_final_score()
                student.classify_academic_rank()

                print("Cap nhat sinh vien thanh cong!")
                return

        print("Khong tim thay sinh vien!")

    def delete_student(self):
        student_id = input("Nhap ma sinh vien can xoa: ").strip()

        for student in self.students:
            if student.id == student_id:

                choice = input(
                    "Ban co chac muon xoa sinh vien nay khong? (Y/N): "
                )

                if choice.lower() == "y":
                    self.students.remove(student)
                    print("Xoa sinh vien thanh cong!")
                else:
                    print("Da huy thao tac xoa!")

                return

        print("Khong tim thay sinh vien!")

    def search_student(self):
        keyword = input("Nhap ten can tim: ").strip().lower()

        found_students = []

        for student in self.students:
            if keyword in student.name.lower():
                found_students.append(student)

        if len(found_students) == 0:
            print("Khong tim thay sinh vien phu hop")
            return

        print("-" * 100)

        print(
            f"{'Ma SV':<10}"
            f"{'Ho Ten':<25}"
            f"{'LT':<10}"
            f"{'TH':<10}"
            f"{'DA':<10}"
            f"{'Tong Ket':<15}"
            f"{'Hoc Luc':<15}"
        )

        print("-" * 100)

        for student in found_students:
            print(
                f"{student.id:<10}"
                f"{student.name:<25}"
                f"{student.theory_score:<10}"
                f"{student.practice_score:<10}"
                f"{student.project_score:<10}"
                f"{student.final_score:<15.2f}"
                f"{student.academic_rank:<15}"
            )


def main():
    manager = StudentManager()

    while True:
        print("\n================ MENU ================")
        print("1. Hien thi danh sach sinh vien")
        print("2. Them sinh vien moi")
        print("3. Cap nhat thong tin sinh vien")
        print("4. Xoa sinh vien")
        print("5. Tim kiem sinh vien theo ten")
        print("6. Thoat")
        print("======================================")

        try:
            choice = int(input("Nhap lua chon cua ban: "))
        except ValueError:
            print("Vui long nhap so tu 1 den 6!")
            continue

        if choice == 1:
            manager.show_all()

        elif choice == 2:
            manager.add_student()

        elif choice == 3:
            manager.update_student()

        elif choice == 4:
            manager.delete_student()

        elif choice == 5:
            manager.search_student()

        elif choice == 6:
            print("Cam on ban da su dung he thong quan ly hoc tap!")
            break

        else:
            print("Lua chon khong hop le!")


if __name__ == "__main__":
    main()
    