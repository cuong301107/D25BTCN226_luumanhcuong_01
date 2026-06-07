import csv
import os

FILE_NAME = "data.csv"

def load_data():
    players = []
    if not os.path.exists(FILE_NAME):
        return players
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["so_tran"] = int(row["so_tran"])
            row["ban_thang"] = int(row["ban_thang"])
            row["kien_tao"] = int(row["kien_tao"])
            row["diem"] = int(row["diem"])
            players.append(row)
    return players

def save_data(players):
    with open(FILE_NAME, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["ma_ct", "ten", "so_tran", "ban_thang", "kien_tao", "diem", "danh_hieu"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(players)

def tinh_diem(bt, kt):
    return bt * 2 + kt

def tinh_danh_hieu(diem):
    if diem > 40:
        return "Vàng"
    if diem > 20:
        return "Bạc"
    return "Đồng"

def hien_thi(players):
    print("\nDANH SÁCH CẦU THỦ")
    if not players:
        print("Danh sách trống")
        return
    print(f"{'Mã':<10}{'Tên':<20}{'Trận':<10}{'BT':<10}{'KT':<10}{'Điểm':<10}{'Danh hiệu'}")
    for p in players:
        print(f"{p['ma_ct']:<10}{p['ten']:<20}{p['so_tran']:<10}{p['ban_thang']:<10}{p['kien_tao']:<10}{p['diem']:<10}{p['danh_hieu']}")

def them_moi(players):
    print("\nTHÊM CẦU THỦ")
    ma = input("Mã cầu thủ: ")
    for p in players:
        if p["ma_ct"] == ma:
            print("Mã đã tồn tại")
            return
    ten = input("Tên: ")
    so_tran = int(input("Số trận: "))
    ban_thang = int(input("Bàn thắng: "))
    kien_tao = int(input("Kiến tạo: "))
    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Chỉ số phải >= 0")
        return
    diem = tinh_diem(ban_thang, kien_tao)
    danh_hieu = tinh_danh_hieu(diem)
    players.append({
        "ma_ct": ma,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem": diem,
        "danh_hieu": danh_hieu
    })
    save_data(players)
    print("Đã thêm")

def cap_nhat(players):
    print("\nCẬP NHẬT CẦU THỦ")
    ma = input("Mã cầu thủ: ")
    for p in players:
        if p["ma_ct"] == ma:
            bt = int(input("Bàn thắng mới: "))
            kt = int(input("Kiến tạo mới: "))
            p["ban_thang"] = bt
            p["kien_tao"] = kt
            p["diem"] = tinh_diem(bt, kt)
            p["danh_hieu"] = tinh_danh_hieu(p["diem"])
            save_data(players)
            print("Đã cập nhật")
            return
    print("Không tìm thấy")

def xoa(players):
    print("\nXÓA CẦU THỦ")
    ma = input("Mã cầu thủ: ")
    for p in players:
        if p["ma_ct"] == ma:
            c = input("Xác nhận xóa (y/n): ")
            if c.lower() == "y":
                players.remove(p)
                save_data(players)
                print("Đã xóa")
            return
    print("Không tìm thấy")

def tim_kiem(players):
    print("\nTÌM KIẾM")
    key = input("Nhập tên hoặc mã: ").lower()
    kq = []
    for p in players:
        if key in p["ten"].lower() or key == p["ma_ct"]:
            kq.append(p)
    if not kq:
        print("Không tìm thấy")
        return
    hien_thi(kq)

def sap_xep(players):
    print("\nSẮP XẾP")
    print("1. Theo điểm giảm dần")
    print("2. Theo bàn thắng giảm dần")
    ch = input("Chọn: ")
    if ch == "1":
        players.sort(key=lambda x: x["diem"], reverse=True)
    elif ch == "2":
        players.sort(key=lambda x: x["ban_thang"], reverse=True)
    else:
        print("Không hợp lệ")
        return
    hien_thi(players)

def thong_ke(players):
    print("\nTHỐNG KÊ DANH HIỆU")
    vang = sum(1 for p in players if p["danh_hieu"] == "Vàng")
    bac = sum(1 for p in players if p["danh_hieu"] == "Bạc")
    dong = sum(1 for p in players if p["danh_hieu"] == "Đồng")
    print("Vàng:", vang)
    print("Bạc:", bac)
    print("Đồng:", dong)

def nhieu_it(players):
    print("\nCẦU THỦ NHIỀU/ÍT DANH HIỆU")
    if not players:
        print("Danh sách trống")
        return
    max_diem = max(p["diem"] for p in players)
    min_diem = min(p["diem"] for p in players)
    print("\nNhiều danh hiệu nhất")
    hien_thi([p for p in players if p["diem"] == max_diem])
    print("\nÍt danh hiệu nhất")
    hien_thi([p for p in players if p["diem"] == min_diem])

def menu():
    players = load_data()
    while True:
        print("\nMENU")
        print("1. Hiển thị")
        print("2. Thêm mới")
        print("3. Cập nhật")
        print("4. Xóa")
        print("5. Tìm kiếm")
        print("6. Sắp xếp")
        print("7. Thống kê danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Nhiều/ít danh hiệu")
        print("0. Thoát")
        ch = input("Chọn: ")
        if ch == "1":
            hien_thi(players)
        elif ch == "2":
            them_moi(players)
        elif ch == "3":
            cap_nhat(players)
        elif ch == "4":
            xoa(players)
        elif ch == "5":
            tim_kiem(players)
        elif ch == "6":
            sap_xep(players)
        elif ch == "7":
            thong_ke(players)
        elif ch == "8":
            thong_ke(players)
        elif ch == "9":
            nhieu_it(players)
        elif ch == "0":
            break
        else:
            print("Không hợp lệ")

menu()
