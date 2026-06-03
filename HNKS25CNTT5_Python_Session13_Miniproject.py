parking_lot = []
next_id = 1

while True:
    print("=========================================")
    print("PẾN XE SỐ - SMART PARKING SYSTEM")
    print("=========================================")
    print("1. Check-in (Thêm xe vào bãi)")
    print("2. Báo cáo tồn kho (In danh sách xe)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Tính tiền & Trả xe)")
    print("5. Thoát chương trình")
    print("=========================================")
    
    user_choice = input("Chọn chức năng (1-5): ").strip()
    
    if user_choice not in ["1", "2", "3", "4", "5"]:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue
        
    choice = int(user_choice)
    
    if choice == 1:
        print("--- VEHICLE CHECK-IN ---")
        
        while True:
            plate = input("Nhập biển số: ").strip()
            if not plate:
                print("[Lỗi]: Dữ liệu không được để trống!")
                continue
                
            is_duplicate = False
            for vehicle in parking_lot:
                if vehicle["plate"].upper() == plate.upper():
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                continue
            break
            
        while True:
            type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if type_input in ["1", "2"]:
                vehicle_type = int(type_input)
                break
            print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            
        while True:
            entry_input = input("Nhập giờ vào (0-23): ").strip()
            if entry_input.isdigit():
                entry_time = int(entry_input)
                if 0 <= entry_time <= 23:
                    break
            print("[Lỗi]: Giờ vào không hợp lệ! Vui lòng nhập số từ 0 đến 23.")
            
        new_vehicle = {
            "id": next_id,
            "plate": plate.upper(),
            "type": vehicle_type,
            "entry_time": entry_time
        }
        
        parking_lot.append(new_vehicle)
        next_id += 1
        print(f"[Thành công]: Xe {plate.upper()} đã được đăng ký vào bãi.")
        
    elif choice == 2:
        print("--- PARKING REPORT ---")
        if not parking_lot:
            print("[Trạng thái]: Bãi xe trống.")
            continue
            
        print(f"{'ID':<5} | {'Biển số':<15} | {'Loại xe':<10} | {'Giờ vào':<8}")
        print("-" * 48)
        for vehicle in parking_lot:
            type_name = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
            print(f"{vehicle['id']:<5} | {vehicle['plate']:<15} | {type_name:<10} | {vehicle['entry_time']:<8}")
            
    elif choice == 3:
        print("--- SEARCH VEHICLE ---")
        search_plate = input("Nhập biển số cần tìm: ").strip()
        
        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"].upper() == search_plate.upper():
                found_vehicle = vehicle
                break
                
        if found_vehicle:
            print("Thông tin xe tìm thấy:")
            print(f"- ID: {found_vehicle['id']}")
            print(f"- Biển số: {found_vehicle['plate']}")
            print(f"- Loại xe: {'Xe máy' if found_vehicle['type'] == 1 else 'Ô tô'}")
            print(f"- Giờ vào: {found_vehicle['entry_time']}h")
        else:
            print(f"[Lỗi]: Không tìm thấy biển số {search_plate.upper()} trong hệ thống!")
            
    elif choice == 4:
        print("--- VEHICLE CHECK-OUT ---")
        checkout_plate = input("Nhập biển số xe ra: ").strip()
        
        target_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"].upper() == checkout_plate.upper():
                target_vehicle = vehicle
                break
                
        if not target_vehicle:
            print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate.upper()} trong hệ thống!")
            continue
            
        while True:
            exit_input = input("Nhập giờ ra (0-23): ").strip()
            if exit_input.isdigit():
                exit_time = int(exit_input)
                if 0 <= exit_time <= 23:
                    if exit_time >= target_vehicle["entry_time"]:
                        break
                    else:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue
            print("[Lỗi]: Giờ ra không hợp lệ! Vui lòng nhập số từ 0 đến 23.")
            
        duration = exit_time - target_vehicle["entry_time"]
        if duration == 0:
            duration = 1
            
        hourly_rate = 5000 if target_vehicle["type"] == 1 else 20000
        total_fee = duration * hourly_rate
        
        print("--- HÓA ĐƠN THANH TOÁN ---")
        print(f"Biển số: {target_vehicle['plate']}")
        print(f"Thời gian đỗ: {duration} giờ")
        print(f"Tổng tiền: {total_fee} VND")
        
        parking_lot.remove(target_vehicle)
        print(f"[Thành công]: Xe {checkout_plate.upper()} đã thanh toán và rời bãi.")
        
    elif choice == 5:
        print("Chương trình kết thúc. Hẹn gặp lại!")
        break