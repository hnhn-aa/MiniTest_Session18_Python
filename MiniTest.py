student_list = [
    {"student_id": "SV01", "student_name": "Nguyễn Văn A", "math_subject": 9.0, "physics_subject": 8.0, "chemistry_subject": 10.0, "average_subject": 9.0, "ranking": "Giỏi"},
    {"student_id": "SV02", "student_name": "Trần Văn B", "math_subject": 8.0, "physics_subject": 7.0, "chemistry_subject": 6.0, "average_subject": 7.0, "ranking": "Khá"}
]

def student_ranking(average_subject):
    if average_subject < 5:
        return "Yếu"
    elif average_subject < 7:
        return "Trung bình"
    elif average_subject < 8:
        return "Khá"
    else:
        return "Giỏi"

def display_student(list_student):
    if not list_student:
        print("Hiện tại chưa có bất kỳ sinh viên nào!")
        return
    print("\nDanh sách sinh viên hiện tại:")
    print("-" * 105)
    print(f"| {'Mã SV':<7} | {'Họ tên':<20} | {'Điểm Toán':<10} | {'Điểm Lý':<10} | {'Điểm Hóa':<10} | {'Điểm TB':<8} | {'Xếp loại':<12} |")
    print("-" * 105)
    for student in list_student:
        print(f"| {student['student_id']:<7} | {student['student_name']:<20} | {student['math_subject']:<10} | {student['physics_subject']:<10} | {student['chemistry_subject']:<10} | {student['average_subject']:<8.2f} | {student['ranking']:<12} |")
    print("-" * 105)

def check_duplicate_id(list_student, student_id):
    for student in list_student:
        if student["student_id"].upper() == student_id.upper():
            return True 
    return False

def check_name(list_student, student_name):
    for student in list_student:
        if student_name.lower() in student["student_name"].lower():
            return True
    return False

def input_subject(subject):
    while True:
        try:
            score_str = input(f"Nhập vào điểm môn {subject}: ").strip()
            if not score_str:
                print(f"Điểm môn {subject} không được để trống!")
                continue
            score = float(score_str)
            if 0 <= score <= 10:
                return score
            else:
                print("Điểm số phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Vui lòng nhập vào một số hợp lệ!")

def student_admission(list_student):
    new_student_id = input("Nhập mã học sinh: ").strip().upper()

    if not new_student_id:
        print("Mã sinh viên không được để trống!")
        return
    
    if check_duplicate_id(list_student, new_student_id):
        print("Mã sinh viên đã tồn tại!")
        return
    
    new_student_name = input("Nhập họ tên học sinh: ").strip().title()

    if not new_student_name:
        print("Tên sinh viên không được để trống!")
        return

    new_math_subject = input_subject("Toán")
    new_physics_subject = input_subject("Lý")
    new_chemistry_subject = input_subject("Hóa")
    
    average_subject = float((new_math_subject + new_physics_subject + new_chemistry_subject) / 3)

    new_student = {
        "student_id": new_student_id,
        "student_name": new_student_name,
        "math_subject": new_math_subject,
        "physics_subject": new_physics_subject,
        "chemistry_subject": new_chemistry_subject,
        "average_subject": average_subject,
        "ranking": student_ranking(average_subject)
    }

    list_student.append(new_student)
    print(f"Đã thêm sinh viên có mã sinh viên {new_student_id} thành công!")

def update_subject(list_student):
    input_student_id = input("Nhập mã học sinh cần cập nhật điểm: ").strip().upper()

    if not input_student_id:
        print("Mã sinh viên không được để trống!")
        return
    
    if not check_duplicate_id(list_student, input_student_id):
        print(f"Không tìm thấy mã sinh viên {input_student_id}!")
        return

    print("--- Nhập lại điểm số mới ---")
    new_math_subject = input_subject("Toán")
    new_physics_subject = input_subject("Lý")
    new_chemistry_subject = input_subject("Hóa")
    
    new_average_subject = float((new_math_subject + new_physics_subject + new_chemistry_subject) / 3)

    for student in list_student:
        if student["student_id"].upper() == input_student_id:
            student["math_subject"] = new_math_subject
            student["physics_subject"] = new_physics_subject
            student["chemistry_subject"] = new_chemistry_subject
            student["average_subject"] = new_average_subject
            student["ranking"] = student_ranking(new_average_subject) 
            break
            
    print(f"Cập nhật điểm cho sinh viên {input_student_id} thành công")

def delete_student(list_student):
    input_student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()

    if not input_student_id:
        print("Mã sinh viên không được để trống!")
        return
    
    if not check_duplicate_id(list_student, input_student_id):
        print(f"Không tìm thấy mã sinh viên {input_student_id}!")
        return
    
    confirm = input(f"Bạn có chắc chắn muốn xóa sinh viên {input_student_id}? (C/K): ").strip().upper()
    if confirm == "C" or confirm == "Y":
        for i, student in enumerate(list_student):
            if student["student_id"].upper() == input_student_id:
                list_student.pop(i)
                print(f"Đã xóa sinh viên {input_student_id} thành công")
                return
    else:
        print("Đã hủy thao tác xóa sinh viên.")

def search_student(list_student):
    while True:
        choice = input("""
=== Chức năng tìm kiếm sinh viên ===
1. Tìm kiếm theo ID 
2. Tìm kiếm theo tên sinh viên
3. Thoát chức năng tìm kiếm
Lựa chọn của bạn: """)
        match choice:
            case "1":
                input_student_id = input("Nhập mã học sinh: ").strip().upper()

                if not input_student_id:
                    print("Mã sinh viên không được để trống!")
                    continue
                
                if not check_duplicate_id(list_student, input_student_id):
                    print(f"Không tìm thấy mã sinh viên {input_student_id}!")
                    continue

                result = [student for student in list_student if student["student_id"].upper() == input_student_id]
                display_student(result)

            case "2":
                input_student_name = input("Nhập họ tên học sinh: ").strip()

                if not input_student_name:
                    print("Tên sinh viên không được để trống!")
                    continue
                
                if not check_name(list_student, input_student_name):
                    print(f"Không tìm thấy sinh viên nào có tên chứa '{input_student_name}'")
                    continue   

                result = [student for student in list_student if input_student_name.lower() in student["student_name"].lower()]
                display_student(result)            

            case "3":
                print("Thoát chức năng tìm kiếm.")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")

def statistic_students(list_student):
    great_count = 0
    good_count = 0
    avg_count = 0
    weak_count = 0

    for student in list_student:
        if student["ranking"] == "Giỏi":
            great_count += 1
        elif student["ranking"] == "Khá":
            good_count += 1
        elif student["ranking"] == "Khá":
            avg_count += 1
        else:
            weak_count += 1

    print("Thống kê")
    print(f"Giỏi: {great_count}, Khá: {good_count}, TB: {avg_count}, Yếu: {weak_count}")

def re_evaluate_all(list_student):
    if not list_student:
        print("Danh sách rỗng, không thể rà soát.")
        return
    for student in list_student:
        student["ranking"] = student_ranking(student["average_subject"])
    print("Đã cập nhật và rà soát lại học lực toàn bộ danh sách sinh viên!")

def main():
    while True:
        choice = input("""
================ HỆ THỐNG QUẢN LÝ SINH VIÊN ================
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực (Rà soát toàn bộ)
8. Thoát 

Lựa chọn của bạn: """)
        match choice:
            case "1":
                display_student(student_list)
            case "2":
                student_admission(student_list)
            case "3":
                update_subject(student_list)
            case "4":
                delete_student(student_list)
            case "5":
                search_student(student_list)
            case "6":
                statistic_students(student_list)
            case "7":
                re_evaluate_all(student_list)
            case "8":
                print("Thoát chương trình. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")

main()