parking_lot = []
next_id = 1
bike_price = 5000
car_price = 10000

while True:
    print("SMART PARKING SYSTEM")
    print("1. Check-in (Đằn ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra và tính phí)")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    choice = int(choice)

    match choice:

        case 1:
            while True:
                plate = input("Nhap bien so: ").strip()

                if plate == "":
                    print("[Lỗi]: Biển số không được để trống!")
                    continue

                exist = False

                for vehicle in parking_lot:
                    if vehicle["plate"].lower() == plate.lower():
                        exist = True
                        break

                if exist:
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                else:
                    break

            while True:
                vehicle_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()

                if not vehicle_type.isdigit():
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue

                vehicle_type = int(vehicle_type)

                if vehicle_type not in [1, 2]:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue

                break

            while True:
                entry_time = input("Nhập giờ vào (0-24): ").strip()

                if not entry_time.isdigit():
                    print("[Lỗi]: Giờ vào không hợp lệ!")
                    continue

                entry_time = int(entry_time)

                if 0 <= entry_time <= 24:
                    break

                print("[Lỗi]: Giờ vào không hợp lệ!")

            parking_lot.append({
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            })

            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi." )

            next_id += 1

        case 2:
            if len(parking_lot) == 0:
                print("[Thông báo]: Bãi xe hiện đang trống.")
            else:
                print(
                    f"{'ID':<5}"
                    f"{'BIEN SO':<20}"
                    f"{'LOAI XE':<15}"
                    f"{'GIO VAO':<10}"
                )

                for vehicle in parking_lot:

                    if vehicle["type"] == 1:
                        vehicle_name = "Xe máy"
                    else:
                        vehicle_name = "Ô tô"

                    print(
                        f"{vehicle['id']:<5}"
                        f"{vehicle['plate']:<20}"
                        f"{vehicle_name:<15}"
                        f"{vehicle['entry_time']:<10}"
                    )

        case 3:
            plate = input("Nhập biển số cần tìm: ").strip()

            found = None

            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    found = vehicle
                    break

            if found:
                print(found)
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")

        case 4:
            plate = input("Nhap bien so: ").strip()

            found = None

            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    found = vehicle
                    break

            if found is None:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue

            while True:
                exit_time = input("Nhap gio ra (0-24): ").strip()

                if not exit_time.isdigit():
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue

                exit_time = int(exit_time)

                if exit_time < found["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue

                break

            parking_time = exit_time - found["entry_time"]

            if found["type"] == 1:
                vehicle_name = "Xe máy"
                fee = parking_time * bike_price
            else:
                vehicle_name = "Ô tô"
                fee = parking_time * car_price

            print("\n===== HÓA ĐƠN =====")
            print(f"Biển số : {found['plate']}")
            print(f"Loại xe : {vehicle_name}")
            print(f"Giờ vào : {found['entry_time']}")
            print(f"Giờ ra  : {exit_time}")
            print(f"Số giờ  : {parking_time}")
            print(f"Phi gui : {fee} VND")

            parking_lot.remove(found)

            print(f"[Thành công]: Xe {found['plate']} đã check-out.")

        case 5:
            print("Đã thoát chương trình")
            break

        case _:
            print(
                "[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!"
            )