

tasks=[
    {
        "id": 'TS001',
        "name":'Thiet ke giao dien App',
        "worker":'Nguyễn Văn Nam',
        "day_number":10,
        "current_day_number":12,
        "so_ngay_lech":2,
        "status":'Bình Thường'
    },
     {
        "id": 'TS002',
        "name":'Thiet ke Mobile App',
        "worker":'Nguyễn Thị Bình',
        "day_number":10,
        "current_day_number":14,
        "so_ngay_lech":4,
        "status":'Quá hạn'
    }
]
def chenh_lech_tien_do(task_list):
    do_chenh_lech = task_list['current_day_number']-task_list['day_number']
    return do_chenh_lech
def statitic(do_chenh_lech):
    if do_chenh_lech < 0:
        return "Hoàn thành sớm"
    if  do_chenh_lech == 0:
        return " Bình thường"
    if  do_chenh_lech >=1 or do_chenh_lech <=3:
        return " Cần tăng tốc"
    if do_chenh_lech > 3:
        return "Quá hạn"
    return
def display_task(task_list):
     if len(task_list) ==0:
        print(f"CHƯA CÓ CÔNG VIỆC TRONG DANH SACH")
        return None
     else:
            print(f"{'ID':<10} |{'Công viêc':<30}|{'Người làm':<20}|{'Số ngày làm':<20}|{"Số ngày thực tế":<20}|{"Chênh lệch ngày":20}|{'Trạng thái':<20}")
            print("="*150)
            for task in task_list:
                print(f"{task['id']:<10} |{task['name']:<30}|{task['worker']:<20}|{task['day_number']:<20}|{task['current_day_number']:<20}|{task['so_ngay_lech']:<20}|{task['status']:<20}")
def add_task(task_list):
    while True:
        new_id = print("Nhập mã công việc muốn thêm")
        find = False
        for id in task_list:
            if new_id == task_list['id']:
                find = True
                continue
        if find == True:
            print("Mã ID công việc đã được sử dụng")
        else:
            name_task = input("Tên Công việc mới").strip()
            new_worker = input(" Tên người phụ trách").strip()
            deadline = int(input("Số ngày hoàn thành công việc")).is_integer()
            new_current_day_number = int(input("Nhập số ngày thực tế hiện tại")).is_integer()
            do_lech = chenh_lech_tien_do(task_list)
            new_status = statitic(do_lech)
            
            new_task = {
                task_list['id']:new_id,
                task_list['name'] :name_task,
                task_list['worker']:name_worker,
                task_list['day_number']:deadline,
                task_list['current_day_number']:new_current_day_number,
                task_list['chenh_lech_ngay']:do_lech
            }
        task_list.append(new_task)
def delete_task():
    pass
def main():
    while True:
        choice=input('''
        =================================
                TASK-MANAGER
        =================================
        1,Hiển thị danh sách công việc
        2,Thêm mới công việc 
        3,Cập nhật tiến độ công việc
        4,Xóa công việc khỏi dự án 
        5,Tìm kiếm công việc
        6,Thống kê trạng thái công việc
        7,Phân loại Tiến độ tự động
        8,Thoát chương trình
        ================================
            Nhập lựa chọn của bro:
                                
    ''')
        match choice:
            case '1':
                display_task(tasks)

            case '2':
                add_task(tasks)
            case '3':
                pass
            case '4':
                pass
            case '5':
                pass
            case '6':
                pass
            case '7':
                pass
            case '8':
                print("Thoát khỏi chương trình")
                break
            case _:
                print("Yêu cầu nhập lại đúng lựa chọn")
main()