ten_quay = "Quầy A"
so_sach = 23
quang_duong_km = 1.25
da_kiem_ke = True
print(type(ten_quay), type(so_sach))
print(type(quang_duong_km), type(da_kiem_ke))

quang_duong_km = 1.25
quang_duong_m = quang_duong_km * 1000
print(quang_duong_m, "m")

do_c = 25
do_f = do_c * 9 / 5 + 32
print(do_f, "°F")

quang_duong_km = 0.85
quang_duong_m = quang_duong_km * 1000
print(quang_duong_km, "km tuong ung", quang_duong_m,"m")

ten = input("Họ tên: An")
tuoi = input("Tuổi: 19")
chieu_cao = input("Chiều cao (m): 1.65")
print(ten, tuoi, chieu_cao)
print(type(tuoi), type(chieu_cao))

so_nhan = int(input("Số nhãn: 12"))
don_gia = float(input("Đơn giá (nghìn đồng): 1.5"))
print("Tổng:", so_nhan * don_gia, "nghìn đồng")

vnd = float(input("Số tiền VND: 250000"))
ty_gia = float(input("VND cho 1 USD: 25000"))
usd = vnd / ty_gia
print(f"{usd:.2f} USD")

dai = float(input("Chiều dài (cm): 12"))
rong = float(input("Chiều rộng 8(cm): "))
print("Diện tích:", dai * rong, "cm²")
print("Chu vi:", 2 * (dai + rong), "cm")