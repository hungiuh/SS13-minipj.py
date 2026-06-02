from datetime import datetime
list_verhicle = [{"id":0,"plate": "xe mẫu", "type": "máy cày", "entry_time":"","status":"active"}]
id_up = 0
chon = ""
while chon != "5":
    chon = input("""QUẢN LÝ BI XE - SMART PARKING
1. Check-in (Đăng ký xe vào)
2. Báo cáo tôn kho (Hien thị danh sách)
3. Tìm kiếm xe (Theo biển sô)
4. Check-out (Xử lý xe ra & Tính phí)
5. Thoát chương trình
Nhập Lựa chọn của bạn (1-5):""")
    match chon:
        case "1":
            while True:
                plate = input("Nhập biển số").strip().upper()
                if plate:
                    break
            while True:
                type = input("Nhập loại xe (XM1, Oto2)")
                if type == "2" :
                    types = "Ô tô"
                    break
                elif type == "1":
                    types = "Xe máy"
                    break
            id_up += 17
            time = datetime.now()
            print(time)
            list_verhicle.append({"id": id_up,"plate": plate, "type": types, "entry_time": time, "status": "active"})
        case "2":
            print(f"Id  | Plate | Type | Entry Time | Status")
            for i,trans in enumerate(list_verhicle):
                print(f"{trans["id"]} | {trans["plate"]} | {trans["type"]} | {trans["entry_time"]} | {trans["status"]}")
        case "3":
            fond = False
            plate = input("Nhập biển số cần tìm")
            for i, trans in enumerate(list_verhicle):
                if trans["plate"] == plate:
                    print(f"Id  | Plate | Type | Entry Time | Status")
                    print(f"{trans["id"]} | {trans["plate"]} | {trans["type"]} | {trans["entry_time"]} | {trans['status']}")
                    fond = True
                    break
            if not fond:
                print(f"Không tìm thấy xe")
        case "4":
            fond = False
            plate = input("Nhập biển số cần out")
            for i, trans in enumerate(list_verhicle):
                if trans["plate"] == plate:
                    print(f"Id  | Plate | Type | Entry Time | Status")
                    print(f"{trans["id"]} | {trans["plate"]} | {trans["type"]} | {trans["entry_time"]} | {trans['status']}")
                    time = datetime.now()
                    if trans["type"] == "Xe máy":
                        money_h = 5000
                    elif trans["type"] == "Ô tô":
                        money_h = 10000
                    import math

                    hours = math.ceil((time - trans["entry_time"]).total_seconds() / 3600)
                    money = hours * money_h
                    print("money phải trả:", money)
                    fond = True
                    break
            if not fond:
                print(f"Không tìm thấy xe")
        case "5":
            print("bye")
        case _ :
            print("Nhập lỗi")