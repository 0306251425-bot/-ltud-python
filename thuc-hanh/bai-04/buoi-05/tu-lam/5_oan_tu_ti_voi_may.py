import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    if (nguoi, may) in {("keo", "bao"), ("bao", "bua"), ("bua", "keo")}:
        return "Thắng"
    return "Thua"
nguoi = input().strip()
if nguoi not in {"keo", "bua", "bao"}:
    print("Không hợp lệ")
else:
    may = may_chon()
    print(f"Máy chọn: {may}")
    print(xac_dinh_ket_qua(nguoi, may))