

rooms = [
    {
        'id' : 'BK001',
        'name_room' : 'Phòng Thảo Luận A',
        'name_user' : 'Phòng Marketing',
        'hour_start' : 9,
        'hour_end' : 12,
        'total_hour' : 3,
        'rank' : 'Tiêu chuẩn'
    }
]


def display_rooms(rooms):
    if not rooms:
        print('Phòng quản lý trống')
        return
    print('========================================================')
    print('===================PHÒNG QUẢN LÝ========================')
    print('========================================================')
    print(f"{'Mã BK' :<5} | {'Tên phòng' :<20} | {'Người đặt' :<20} | {'Giờ bắt đầu' :<5} | {'Giờ kết thúc' :<5} | {'Thời lượng' :<5} | {'Phân loại' :<10}")
    for index , values in enumerate(rooms , start = 1 ):
        print(
            f"{values['id'] :<5} |",
            f"{values['name_room'] :<20} |",
            f"{values['name_user'] :<20} |",
            f"{values['hour_start'] :<5} |",
            f"{values['hour_end'] :<5} |",
            f"{values['total_hour'] :<5} |",
            f"{values['rank'] :<10} |"
        )

def check_id(rooms , input_id):
    for index , values in enumerate(rooms):
        if input_id == values['id']:
            return index
    return -1


def check_rank_by_total_hour(hours):
    if hours < 2:
        return 'Ngắn'
    elif hours >= 2 and hours < 4:
        return 'Tiêu chuẩn'
    elif hours >= 4 and hours < 6:
        return 'Dài'
    else:
        return 'Quá tải ( Cần xem xét lại )'

def add_rooms(rooms):
    while True:
        id_input = input('Nhập mã phòng họp:').strip().upper()
        if not id_input:
            print('Bạn phải nhập mã phòng họp')
        
        if check_id(rooms , id_input) != -1:
            print('Mã phòng họp có trong danh sách')
        else:
            break
    
    while True:
        name_room_input = input('Nhập tên phòng họp:').strip()
        if not name_room_input:
            print('Tên phòng họp không được để trống - Xin vui lòng nhập')
        else:
            break
    while True:
        name_user_input = input('Nhập tên người / phòng ban đặt:').strip()
        if not name_user_input:
            print('Tên người đặt / phòng ban đặt không được để trống')
        else:
            break
    while True:
        try:
            hour_start_input = int(input('Nhập giờ bắt đầu:'))
            if hour_start_input < 0 or hour_start_input > 24:
                print('Giờ bạn nhập không đúng - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số nguyên - Xin vui lòng nhập lại')
    while True:
        try:
            hour_end_input = int(input('Nhập giờ kết thúc:'))
            if hour_end_input < 0 or hour_end_input > 24:
                print('Giờ bạn nhập không đúng - Xin vui lòng nhập lại ')
            elif hour_end_input < hour_start_input:
                print('Giờ kết thúc phải lớn hơn giờ bắt đầu')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số nguyên dương - Xin vui lòng nhập lại')
    total_hour_input = hour_end_input - hour_start_input
    rooms.append(
        {
        'id' : id_input,
        'name_room' : name_room_input,
        'name_user' : name_user_input,
        'hour_start' : hour_start_input,
        'hour_end' : hour_end_input,
        'total_hour' : total_hour_input,
        'rank' : check_rank_by_total_hour(total_hour_input)
        }
    )
    print('Thêm thành công phòng ban mới')



def update_rooms(rooms):
    while True:
        id_input = input('Nhập mã phòng họp:').strip().upper()
        if not id_input:
            print('Bạn phải nhập mã phòng họp')
        
        if check_id(rooms , id_input) == -1:
            print('Mã phòng họp không có trong danh sách')
        else:
            break
    index = check_id(rooms , id_input)
    while True:
        name_room_input = input('Nhập tên phòng họp:').strip()
        if not name_room_input:
            print('Tên phòng họp không được để trống - Xin vui lòng nhập')
        else:
            break
    while True:
        try:
            hour_start_input = int(input('Nhập giờ bắt đầu:'))
            if hour_start_input < 0 or hour_start_input > 24:
                print('Giờ bạn nhập không đúng - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số nguyên - Xin vui lòng nhập lại')
    while True:
        try:
            hour_end_input = int(input('Nhập giờ kết thúc:'))
            if hour_end_input < 0 or hour_end_input > 24:
                print('Giờ bạn nhập không đúng - Xin vui lòng nhập lại ')
            elif hour_end_input < hour_start_input:
                print('Giờ kết thúc phải lớn hơn giờ bắt đầu')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số nguyên dương - Xin vui lòng nhập lại')
    total_hour_update = hour_end_input - hour_start_input
    rooms[index]['name_room'] = name_room_input
    rooms[index]['hour_start'] = hour_start_input
    rooms[index]['hour_end'] = hour_end_input
    rooms[index]['total_hour'] = total_hour_update
    rooms[index]['rank'] = check_rank_by_total_hour(total_hour_update)
    print('Đã cập nhật thành công phòng họp')

def delete_rooms(rooms):
    while True:
        id_input = input('Nhập mã phòng ban cần xóa: ').strip().upper()
        index = check_id(rooms, id_input)
        if index == -1:
            print('Không tìm thấy phòng ban - Vui lòng nhập lại')
        else:
            while True:
                confirm = input(
                    'Bạn có chắc muốn xóa phòng ban này? (Y/N): '
                ).strip().upper()
                if confirm == 'Y':
                    rooms.pop(index)
                    print('Xóa phòng ban thành công')
                    return
                elif confirm == 'N':
                    print('Đã hủy thao tác xóa')
                    return
                else:
                    print('Vui lòng nhập Y hoặc N')

def search_rooms(rooms):
    while True:
        print('''
            ====================================
            1. Tìm kiếm chính xác theo Mã BK
            2. Tìm kiếm gần đúng (không phân biệt hoa thường) theo Tên phòng họp
            3. Thoát
        ''')
        while True:
            try:
                choose = int(input('Nhập cách xóa của bạn:'))
                if choose < 1 or choose > 3:
                    print('Xin vui lòng nhập lại chức năng tìm kiếm')
                else:
                    break
            except ValueError:
                print('Bạn phải nhập số nguyên dương - Xin vui lòng nhập lại')
        match choose:
            case 1:
                while True:
                    search_id = input('Nhập mã phòng ban:').strip().upper()
                    index = check_id(rooms , search_id)
                    if index != -1:
                        print(f"{'Mã BK':<10}|{'Tên':<20}|{'Phân loại'}")
                        print(
                            f"{rooms[index]['id']:<10} |"
                            f"{rooms[index]['name_room']:<20} |"
                            f"{rooms[index]['rank']} |"
                        )
                        break
                    else:
                        print('Không tìm thấy mã phòng ban này')
            case 2:
                name_search = input('Nhập tên để tìm kiếm:').strip().lower()
                found = False
                for values in rooms:
                    if name_search in values['name_room'].lower():
                        print(f"{'Mã BK':<10} | {'Tên phòng ban':<20} | {'Phân loại'}")
                        print(
                            f"{values['id']:<10} | "
                            f"{values['name_room']:<25} | "
                            f"{values['rank']}"
                        )
                        found = True
                if found == False:
                    print('Không tìm thấy tên phòng ban')
            case 3:
                print('Thoát')
                break

def thong_ke(rooms):
    ngan = 0
    tieu_chuan = 0
    dai = 0
    qua_tai = 0

    for values in rooms:
        if values['rank'] == 'Ngắn':
            ngan += 1
        elif values['rank'] == 'Tiêu chuẩn':
            tieu_chuan += 1
        elif values['rank'] == 'Dài':
            dai += 1
        elif values['rank'] == 'Quá tải':
            qua_tai += 1
    print('\n ===== Thống kê mật độ sử dụng ====')
    print(f'Ngắn: {ngan}')
    print(f'Dài: {dai}')
    print(f'Tiêu chuẩn: {tieu_chuan}')
    print(f'Quá tải: {qua_tai}')

def phan_loai_gio(rooms):
    print('Dưới 2 giờ là NGẮN')
    print('Từ 2 giờ đến dưới 4 giờ là TIÊU CHUẨN')
    print('Từ 4 giờ đến dưới 6 giờ là DÀI')
    print('Từ 6 giờ trở lên QUÁ TẢI')

while True:
    print('''
            =====================================================
            1. Hiển thị danh sách lịch đặt
            2. Đăng ký lịch đặt phòng mới
            3. Cập nhật thông tin lịch hẹn
            4. Hủy / Xóa lịch đặt phòng
            5. Tìm kiếm lịch đặt phòng
            6. Thống kê mật độ sử dụng
            7. Phân loại khung giờ tự động
            8. Thoát chương trình
    ''')
    while True:
        try:
            choice = int(input('Nhập lựa chọn:'))
            if choice < 1 or choice > 8:
                print('Bạn không nhập đúng theo yêu cầu - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số nguyên dương')
    match choice:
        case 1:
            display_rooms(rooms)
        case 2:
            add_rooms(rooms)
        case 3:
            update_rooms(rooms)
        case 4:
            delete_rooms(rooms)
        case 5:
            search_rooms(rooms)
        case 6:
            thong_ke(rooms)
        case 7:
            phan_loai_gio(rooms)
        case 8:
            print('Thoát chương trình')
            break
        case _:
            print('Bạn nhập sai yêu cầu - Xin vui lòng nhập lại')


