# Khởi tạo dữ liệu mẫu ban đầu
vehicles = [
    {'id': 1, 'plate': '29A-12345', 'type': 1, 'entry_time': 8}, 
    {'id': 2, 'plate': '30B-99999', 'type': 2, 'entry_time': 9} 
]

while True:
    print('='*60)
    print(f"{'QUẢN LÝ BÃI XE - SMART PARKING':^60}")
    print('='*60)
    print('''    1. Check-in (Đăng ký xe vào)
    2. Báo cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình''')
    print('='*60)
    
    choice = input('Nhập lựa chọn của bạn (1-5): ').strip()
    
    match choice:
        case '1':
            print("\n--- TẠO PHIẾU CHECK-IN ---")
            new_plate = input('Nhập mã biển số xe check-in: ').strip()
            if not new_plate:
                print('[Lỗi]: Mã biển số xe không được để trống!')
                continue
                
            is_duplicate = False
            for vehicle in vehicles:
                if vehicle['plate'] == new_plate:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print('[Lỗi]: Biển số xe đã tồn tại trong bãi!')
                continue
            
            while True:
                try:
                    new_type = int(input('Nhập loại xe (1: Xe máy, 2: Ô tô): '))
                    if new_type == 1 or new_type == 2:
                        break
                    print('[Lỗi]: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô). Vui lòng nhập lại!')
                except ValueError:
                    print('[Lỗi]: Định dạng không hợp lệ! Vui lòng nhập số nguyên (1 hoặc 2).')
            
            while True:
                try:
                    new_time = int(input('Nhập giờ vào (Số nguyên Dương): '))
                    if new_time >= 0:
                        break
                    print('[Lỗi]: Thời gian vào bãi phải lớn hơn hoặc bằng 0!')
                except ValueError:
                    print('[Lỗi]: Định dạng giờ không hợp lệ! Vui lòng nhập số nguyên.')
            
            next_id = vehicles[-1]['id'] + 1 if vehicles else 1
            
            vehicles.append({
                'id': next_id,
                'plate': new_plate,
                'type': new_type,
                'entry_time': new_time
            })
            print(f'[Thành công]: Xe ID {next_id} đã check-in thành công!\n')
                
        case '2':
            print()
            if not vehicles:
                print('Thông báo: Bãi xe hiện đang trống!\n')
                continue
            print('-'*60)
            print(f"{'DANH SÁCH XE CHECK-IN':^60}")
            print('-'*60)
            print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<12} | {'Giờ vào':<10}")
            print('-'*60)
            for v in vehicles:
                type_str = "Xe máy" if v['type'] == 1 else "Ô tô"
                print(f"{v['id']:<5} | {v['plate']:<15} | {type_str:<12} | {v['entry_time']:<10}")
            print()
            
        case '3':
            print()
            search_plate = input('Nhập biển số xe cần tìm: ').strip()
            if not search_plate:
                print('[Lỗi]: Biển số tìm kiếm không được để trống!')
                continue
                
            found_vehicle = None
            for v in vehicles:
                if v['plate'] == search_plate:
                    found_vehicle = v
                    break
            
            if found_vehicle:
                print(f"Thông tin chi tiết: {found_vehicle}")
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thống!")
            print()

        case '4':
            print()
            checkout_plate = input('Nhập biển số xe cần ra: ').strip()
            if not checkout_plate:
                print('[Lỗi]: Biển số xe không được để trống!')
                continue
                
            found_vehicle = None
            for v in vehicles:
                if v['plate'] == checkout_plate:
                    found_vehicle = v
                    break
            
            if not found_vehicle:
                print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
                continue
                
            while True:
                try:
                    exit_time = int(input('Nhập giờ ra: '))
                    if exit_time >= found_vehicle['entry_time']:
                        break
                    print('[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!')
                except ValueError:
                    print('[Lỗi]: Định dạng giờ không hợp lệ! Vui lòng nhập số nguyên.')
            
            fee = 15000 if found_vehicle['type'] == 1 else 50000
            print(f"Tổng phí phải trả: {fee} VNĐ")
            
            vehicles.remove(found_vehicle)
            print(f"[Thành công]: Đã xóa xe ID {found_vehicle['id']} thành công!")
            print()
            
        case '5':
            print('\nGood bye!')
            break
            
        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5!')