HOC_PHI = 60000  # Thay bằng giá trị đúng theo MSSV của bạn!

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    """Đăng ký sinh viên vào lớp kỹ năng nếu lớp tồn tại, còn chỗ và chưa đăng ký."""
    if ma_sv is None or str(ma_sv).strip() == "":
        return False

    
    for item in lop:
        if item["ma"] == ma_lop:
            if len(item["ds_sv"]) >= item["si_so"]:
                return False
            if ma_sv in item["ds_sv"]:
                return False
            item["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    """In thông tin các lớp kỹ năng và trả về tổng học phí đã thu."""
    tong_luot = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        tong_luot += so_sv
        print(
            f"Mã lớp: {item['ma']} | Tên lớp: {item['ten']} | "
            f"Đã đăng ký: {so_sv}/{item['si_so']}"
        )
    return tong_luot * HOC_PHI

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print("ĐK L01 - SV01:", dang_ky("L01", "SV01"))   # True
    print("ĐK trùng:", dang_ky("L01", "SV01"))        # False
    print("ĐK L01 - SV02:", dang_ky("L01", "SV02"))   # True
    print("ĐK đầy lớp:", dang_ky("L01", "SV03"))      # False
    print("ĐK sai lớp:", dang_ky("L99", "SV03"))      # False
    print("ĐK L02 - SV02:", dang_ky("L02", "SV02"))   # True
    tong_phi = xem_lop()
    print("Tổng học phí đã thu:", tong_phi)