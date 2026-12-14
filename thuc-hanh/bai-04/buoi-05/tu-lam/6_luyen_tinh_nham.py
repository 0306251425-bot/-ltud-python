import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    return a, b, a + b
def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    return diem_dung if tra_loi == dap_an else 0
a, b, dap_an = tao_cau_hoi()
print(f"Tính: {a} + {b} = ?")
diem = cham_cau_tra_loi(int(input()), dap_an)
print("Chính xác!" if diem > 0 else f"Chưa đúng. Đáp án là {dap_an}.")
print(f"Điểm: {diem}")