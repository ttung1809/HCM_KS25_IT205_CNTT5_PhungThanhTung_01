employess_list = [
    {
        'id':'NV001',
        'name':'Nguyen Van A',
        'salary':400000,
        'day_work':25,
        'allowance':1500000,
        'total_income':11500000,
        'classification':'Khá'
    }
]


def show_menu(menu_title,witdh,display_char,break_char,*options):
    print(f" {menu_title} ".center(witdh,display_char))
    print(break_char*witdh)

    
    for index,option in enumerate(options,1):
        print(f"{index}. {option}")
    
    print(break_char*witdh)

def show_head():
    print(
        f"{'ID':<10}"
        f"{'Họ Và Tên':<35}"
        f"{'Luơng cơ bản (VNĐ)':<25}"
        f"{'Số ngày công làm việc':<30}"
        f"{'Tiền phụ cấp (VNĐ)':<25}"
        f"{'Tổng thu nhập':<25}"
        f"{'Phân loại thu nhập':<15}"
    )
    print("-"*180)

def show_info(item):
    print(
        f"{item['id']:<10}"
        f"{item['name']:<35}"
        f"{item['salary']:<25}"
        f"{item['day_work']:<30}"
        f"{item['allowance']:<25}"
        f"{item['total_income']:<25}"
        f"{item['classification']:<15}"
    )

def show_employee():
    if len(employess_list) == 0:
        print("Danh sách nhân viên trống!")
        return

    show_head()
    for item in employess_list:
        show_info(item)

def is_duplicate_id(id):
    for item in employess_list:
        if id.strip().upper() == item['id'].strip().upper():
            return True
    return False

def input_empty_string(message):
    while True:
        value = input(message).strip()
        if value != "":
            return value
        print("Không được để trống!")

def input_check_num(message):
    while True:
        try:
            salary = float(input(message))
            if salary <= 0:
                print("Không được nhập vào số âm")
                continue
        except ValueError:
            print("Giá trị nhập vào không hợp lệ!")
            continue
        return salary

def day_work_check(message):
    while True:
        try:
            day_work = int(input(message))
            if day_work < 0 or day_work > 31:
                print("Ngày công chỉ nằm trong khoảng 1-31 ngày!")
                continue
        except ValueError:
            print("Giá trị nhập vào không hợp lệ!")
            continue
        return day_work

def caculate_total_income(salary_input,day_work_input,allowance_input):
    return (salary_input*day_work_input) + allowance_input

def set_classification(total_imcome):
    if total_imcome < 9000000:
        return 'Thấp'
    elif total_imcome >= 9000000 and total_imcome < 15000000:
        return 'Trung bình'
    elif total_imcome >= 15000000 and total_imcome < 30000000:
        return 'Khá'
    else:
        return 'Cao'
    
def add_employee():
    while True:
        id_input = input_empty_string("Nhập ID nhân viên: ")
        if is_duplicate_id(id_input) == True:
            print("ID đã tồn tại trên hệ thống!")
            continue
        else:
            break
    name_input = input_empty_string("Nhập họ và tên nhân viên: ")
    salary_input = input_check_num("Nhập số tiền lương: ")
    day_work_input = day_work_check("Nhập số ngày công: ")
    allowance_input = input_check_num("Nhập phụ cấp: ")
    total_imcome = caculate_total_income(salary_input,day_work_input,allowance_input)
    classification = set_classification(total_imcome)

    new_employee = {
        'id':id_input,
        'name':name_input,
        'salary':salary_input,
        'day_work':day_work_input,
        'allowance':allowance_input,
        'total_income':total_imcome,
        'classification':classification
    }

    employess_list.append(new_employee)
    print("Thêm thành công!")

def update_employee_info():
    id_input = input_empty_string("Nhập ID nhân viên: ")
    found = False
    for item in employess_list:
        if id_input.strip().upper() == item['id'].strip().upper():
            found = True

            name_input = input_empty_string("Nhập họ và tên nhân viên: ")
            salary_input = input_check_num("Nhập số tiền lương: ")
            day_work_input = day_work_check("Nhập số ngày công: ")
            allowance_input = input_check_num("Nhập phụ cấp: ")
            total_imcome = caculate_total_income(salary_input,day_work_input,allowance_input)
            classification = set_classification(total_imcome)

            item['name'] = name_input
            item['salary'] = salary_input
            item['day_work'] = day_work_input
            item['allowance'] = allowance_input
            item['total_income'] = total_imcome
            item['classification'] = classification

            print("Cập nhật thành công!")
    if found != True:
        print(f"Không tìm thấy ID: {id_input}!")

def delete_employee():
    id_input = input_empty_string("Nhập ID nhân viên: ")
    found = False
    for item in employess_list:
        if id_input.strip().upper() == item['id'].strip().upper():
            found = True
            user_choice = input(f"Bạn có chắc muốn xoá nhân viên {id_input} không? (Y/N): ")
            if user_choice.upper() == 'Y':
                employess_list.remove(item)
                print("Đã xoá thành công!")
            elif user_choice.upper() == 'N':
                print("Người dùng chọn huỷ. Quay về menu")
                break
            else:
                print("Lựa chọn không hợp lệ!")
    if found != True:
        print(f"Không tìm thấy ID: {id_input}!")

def find_employee():
    while True:
        show_menu(
        "Menu tìm kiếm nhân viên",
        50,
        "=",
        "-",
        "Tìm kiếm bằng ID",
        "Tìm kiếm bằng Tên nhân viên",
        "Quay về menu"
        )
        try:
            user_choice = int(input("Mời nhập lựa chọn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ(phải là chữ số từ 1 - 3)!")
            continue
        match(user_choice):
            case 1:
                id_input = input_empty_string("Nhập ID nhân viên: ")
                found = False
                for item in employess_list:
                    if id_input.strip().upper() == item['id'].strip().upper():
                        found = True
                        show_head()
                        show_info(item)
                        print("-"*180)
                if found != True:
                    print(f"Không tìm thấy ID {id_input}!")
            case 2:
                name_input = input_empty_string("Nhập tên nhân viên: ")
                found = False
                first = True
                for item in employess_list:
                    if name_input.strip().upper() in item['name'].strip().upper():
                        found = True
                        if first == True:
                            show_head()
                            first = False
                        show_info(item)
                
                print("-"*180)
                if found != True:
                    print(f"Không tìm thấy tên {name_input}!")      
            case 3:
                print("Quay về menu")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
                continue
def statistical_employee():
    counts = {
        'Thấp':0,
        'Trung bình':0,
        'Khá':0,
        'Cao':0
    }
    print("-"*180)
    for item in employess_list:
        counts[item['classification']] += 1
    print(f"{'Phân loại':<25}| {'Số lượng nhân viên':<30}")
    for type,count in enumerate(counts,0):
        print(f"{count:<25}| {counts[count]:<30}")

def main():
    while True:
        show_menu(
        "ỨNG DỤNG QUẢN LÝ NHÂN SỰ",
        50,
        "=",
        "-",
        "Hiển thị danh sách nhân viên",
        "Tiếp nhận nhân viên mới",
        "Cập nhật thông tin và ngày công",
        "Xoá nhân viên",
        "Tìm kiếm nhân viên",
        "Thống kê quỹ lương và nhân sự",
        "Thoát chương trình"
        )
        try:
            choice = int(input("Mời nhập lựa chọn: "))
        except ValueError:
            print("Lựa chọn không hợp lệ! Vui lòng chọn số 1 - 7!")
            continue
        match(choice):
            case 1:
                show_employee()
                continue
            case 2:
                add_employee()
                continue
            case 3:
                update_employee_info()
                continue
            case 4:
                delete_employee()
                continue
            case 5:
                find_employee()
                continue
            case 6:
                statistical_employee()
                continue
            case 7:
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
                continue      
main()
