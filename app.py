HOC_PHI = 40000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    lop_dk = tim_lop(ma_lop)
    if lop_dk is None:
        return False
    ds_sv = lop_dk["ds_sv"]
    if ma_sv in ds_sv or len(ds_sv) >= lop_dk["si_so"]:
        return False
    ds_sv.append(ma_sv)
    return True


def xem_lop():
    tong_luot = 0
    for item in lop:
        so_sv = len(item["ds_sv"])
        print(f"{item['ma']} - {item['ten']}: {so_sv}/{item['si_so']}")
        tong_luot += so_sv
    return tong_luot * HOC_PHI


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    nguon = tim_lop(lop_cu)
    if nguon is None or ma_sv not in nguon["ds_sv"]:
        return False
    if not dang_ky(lop_moi, ma_sv):
        return False
    nguon["ds_sv"].remove(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
