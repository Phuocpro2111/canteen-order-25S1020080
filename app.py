PHI_DONG_GOI = 1000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def _tim_mon(ma_mon):
    for item in mon:
        if item["ma"] == ma_mon:
            return item
    return None


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0: return False
    item = _tim_mon(ma_mon)
    if item is None:
        return False

    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > item["con_lai"]:
        return False

    gio_hang[ma_mon] = so_luong_moi
    return True


def xem_gio_hang():
    def xem_gio_hang():
    if not gio_hang:
        return 0

    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            thanh_tien = item["gia"] * so_luong
            tong_tien += thanh_tien
            print(f"{item['ten']} | SL: {so_luong} | Thanh tien: {thanh_tien}")
# Tong tien chua bao gom PHI_DONG_GOI
    return tong_tien


def thanh_toan(tien_khach_dua):
    if not gio_hang or tien_khach_dua < 0:
        return -1

    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is None:
            return -1
        tong_tien_mon += item["gia"] * so_luong

    can_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < can_tra:
        return -1

    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        item["con_lai"] -= so_luong

    gio_hang.clear()
    return tien_khach_dua - can_tra
    

if __name__ == "__main__":
    print("Đặt món căng tin")