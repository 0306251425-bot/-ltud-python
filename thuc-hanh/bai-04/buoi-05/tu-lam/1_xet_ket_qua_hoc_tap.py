def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3
def du_dieu_kien(diem_1, diem_2, diem_3):
    return tinh_diem_trung_binh(diem_1, diem_2, diem_3) >= 5 and min(diem_1, diem_2, diem_3) >= 3
d1, d2, d3 = float(input()), float(input()), float(input())
print(f"{tinh_diem_trung_binh(d1, d2, d3):.2f}")
print("Đạt" if du_dieu_kien(d1, d2, d3) else "Chưa đạt")