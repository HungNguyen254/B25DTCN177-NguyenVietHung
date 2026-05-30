student = [
    {
    "id": "SV001",
    "ten": "Nguyen Van A",
    "diem_toan": 8.5,
    "diem_ly": 7.0,
    "diem_hoa": 9.0,
    "diem_tb": 8.17, 
    "xep_loai": "Giỏi" 
    }
]
while True:
    print('==========Menu==========')
    print('1.Hiển thị danh sách sinh viên')
    print('2.Thêm mới sinh viên	')
    print('3.Cập nhật thông tin sinh viên')
    print('4.Xoá sinh viên')
    print('5.Tìm kiếm sinh viên')
    print('6.Sắp xếp danh sách sinh viên')
    print('7.Thống kê điểm TB')
    print('8.Liệt kê sinh viên có điểm TB cao nhất / thấp nhất')
    print('9.Phân loại học lực sinh viên')
    print('10.Thoat')
    Choose = input('Nhập lựa chọn của bạn')
    match Choose:
        case '1':
            print(f'{'ID':<5} | {'Tên':<15} | {'Toán':>5} | {'Lý':>5} | {'Hóa':>5} | {'TB':>5} | {'Xếp loại':<10}')
            for index,name in enumerate(student):
                print(f'{name['id']:<5} | {name['ten']:<15} | {name['diem_toan']:>5} | {name['diem_ly']:>5} | {name['diem_hoa']:>5} | {name['diem_tb']:>5} | {name['xep_loai']:<9}')
        case '2':
            New_student_id = input('Nhập mã sinh vien mới: ').upper().strip()
            for i in student:
                while New_student_id == i['id']:
                    print("Mã sinh vien không được trùng")
                    New_student_id = input('Nhập mã sinh vien mới: ').upper().strip()
            New_student_name = input('Nhập tên của sinh vien mới').strip().title()
            New_student_match_score = float(input('Nhập điểm toán của sinh vien: '))
            while New_student_match_score < 0 or New_student_match_score > 10:
                print('điểm của sinh vien không được nhỏ hơn 0 hoặc lớn hơn 10')
                New_student_match_score = float(input('Nhập điểm toán của sinh vien: '))
            New_student_physic_score = float(input('Nhập điểm lý của sinh vien: '))
            while New_student_physic_score < 0 or New_student_physic_score > 10:
                print('điểm của sinh vien không được nhỏ hơn 0 hoặc lớn hơn 10')
                New_student_physic_score = float(input('Nhập điểm vật lý của sinh vien: '))
            New_student_Chemistry_score = float(input('Nhập điểm hóa của sinh vien: '))
            while New_student_Chemistry_score < 0 or New_student_Chemistry_score > 10:
                print('điểm của sinh vien không được nhỏ hơn 0 hoặc lớn hơn 10')
                New_student_Chemistry_score = float(input('Nhập điểm hóa của sinh vien: '))
            Avg_score = float((New_student_match_score + New_student_physic_score + New_student_Chemistry_score)/3)
            if 8.0<Avg_score <10.0:
                rating = 'Giỏi'
            elif 7.0 < Avg_score < 8.0:
                rating = 'Khá'
            elif 5.0< Avg_score < 7:
                rating = 'TB'
            else:
                rating = 'Yếu'
            New_student = {
                'id' : New_student_id,
                'ten' : New_student_name,
                'diem_toan' : New_student_match_score,
                'diem_ly' : New_student_physic_score,
                'diem_hoa': New_student_Chemistry_score,
                'diem_tb' : round(Avg_score,2),
                'xep_loai': rating
            }
            student.append(New_student)
            print('Đã thêm sinh viên mới thành công')
        case '3':
            Update_student_info = input('Nhập mã sinh vien cần sửa: ').strip().upper()
            for index,name in enumerate(student):
                if Update_student_info == name['id']:
                    Update_match_score = float(input('Nhập điểm toán mới của sinh viên: '))
                    while Update_match_score < 0 or Update_match_score > 10:
                        print('Điểm không được nhỏ hơn 0 hoặc lớn hơn 10')
                        Update_match_score = float(input('Nhập điểm toán mới của sinh viên: '))
                    Update_physic_score = float(input('Nhập điểm lý mới của sinh viên: '))
                    while Update_physic_score < 0 or Update_physic_score > 10:
                        print('Điểm không được nhỏ hơn 0 hoặc lớn hơn 10')
                        Update_physic_score = float(input('Nhập điểm vật lý mới của sinh viên: '))
                    Update_chemistry_score = float(input('Nhập điểm hóa mới của sinh viên: '))
                    while Update_chemistry_score < 0 or Update_chemistry_score > 10:
                        print('Điểm không được nhỏ hơn 0 hoặc lớn hơn 10')
                        Update_chemistry_score = float(input('Nhập điểm hóa mới của sinh viên: '))
                    New_avg_Score = float(round((Update_match_score+Update_physic_score+Update_chemistry_score)/3))
                    if 8.0<New_avg_Score <10.0:
                        new_rating = 'Giỏi'
                    elif 7.0 < New_avg_Score < 8.0:
                        new_rating = 'Khá'
                    elif 5.0< New_avg_Score < 7:
                        new_rating = 'TB'
                    else:
                        new_rating = 'Yếu'
                    name['diem_toan'] = Update_match_score
                    name['diem_ly'] = Update_physic_score
                    name['diem_hoa'] = Update_chemistry_score
                    name['diem_tb'] = New_avg_Score
                    name['xep_loai'] = new_rating
                    print('Đã cập nhật thông tin sinh viên thành công')
                else:
                    print('Không tìm thấy sinh viên')
        case '4':
            Delete_student = input('Nhập mã sinh viên muốn xóa: ').upper().strip()
            for i in student:
                if i['id'] == Delete_student:
                    confirm_delete = input(f'Bạn có chắc muốn xóa sinh viên {Delete_student}(Y/N):').upper().strip()
                    if confirm_delete == 'Y':
                        student.remove(i)
                    elif confirm_delete == 'N':
                        print('Đã hủy xóa')
                    else:
                        print('sai cú pháp')
                else:
                    print('Không tìm thấy sinh viên')
        case '5':
            Search_student = input('Nhập mã sinh viên muốn tìm kiếm: ').upper().strip()
            for i,name in enumerate(student):
                if Search_student == name['id'] or Search_student in name['id']:
                    print(f'{'ID':<5} | {'Tên':<15} | {'Toán':>5} | {'Lý':>5} | {'Hóa':>5} | {'TB':>5} | {'Xếp loại':<10}')
                    print(f'{name['id']:<5} | {name['ten']:<15} | {name['diem_toan']:>5} | {name['diem_ly']:>5} | {name['diem_hoa']:>5} | {name['diem_tb']:>5} | {name['xep_loai']:<9}')
        case '6':
            student.sort(key=lambda x: x['diem_tb'])
            print(f'{'ID':<5} | {'Tên':<15} | {'Toán':>5} | {'Lý':>5} | {'Hóa':>5} | {'TB':>5} | {'Xếp loại':<10}')
            for index,name in enumerate(student):
                print(f'{name['id']:<5} | {name['ten']:<15} | {name['diem_toan']:>5} | {name['diem_ly']:>5} | {name['diem_hoa']:>5} | {name['diem_tb']:>5} | {name['xep_loai']:<9}')
        case '7':
            count_good = 0
            count_great = 0
            count_avg = 0
            count_weak = 0
            for i in student:
                if i['xep_loai'] == 'Giỏi':
                    count_good += 1
                elif i['xep_loai'] == 'Khá':
                    count_great += 1
                elif i['xep_loai'] == 'TB':
                    count_avg += 1
                else:
                    count_weak += 1
            print('Số học sinh xếp loại giỏi: ',count_good)
            print('Số học sinh xếp loại khá: ',count_great)
            print('Số học sinh xếp loại trung bình: ',count_avg)
            print('Số học sinh xếp loại yếu: ',count_weak)
        case '8':
            from operator import itemgetter
            cao_nhat = max(student, key=itemgetter('diem_tb'))
            thap_nhat = min(student, key=itemgetter('diem_tb'))
            print(f"Cao nhất: {cao_nhat['ten']} - {cao_nhat['diem_tb']}")
            print(f"Thấp nhất: {thap_nhat['ten']} - {thap_nhat['diem_tb']}")
        case '10':
            break
