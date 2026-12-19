import tien_in
so_trang = int(input("Nhập số trang: "))
don_gia = int(input("Nhập đơn giá: "))
tien, tong_tien = tien_in.tinh_thanh_toan(so_trang, don_gia)
print(f"Tiền in: {tien}")
print(f"Tổng tiền (có phí đóng gáy): {tong_tien}")