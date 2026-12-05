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

so_nhan = int(input("Số nhãn: "))
don_gia = float(input("Đơn giá (nghìn đồng): "))
print("Tổng:", so_nhan * don_gia, "nghìn đồng")

vnd = float(input("Số tiền VND: "))
ty_gia = float(input("VND cho 1 USD: "))
usd = vnd / ty_gia
print(f"{usd:.2f} USD")

dai = float(input("Chiều dài (cm): "))
rong = float(input("Chiều rộng (cm): "))
print("Diện tích:", dai * rong, "cm²")
print("Chu vi:", 2 * (dai + rong), "cm")

pi = 3.14159
ban_kinh = float(input("Bán kính (cm): "))
dien_tich = pi * ban_kinh ** 2
print(f"{dien_tich:.2f} cm²")

n = int(input("Số nguyên: "))
print("Có chẵn không?", n % 2 == 0)

tuoi_a = int(input("Tuổi A: "))
tuoi_b = int(input("Tuổi B: "))
print("A lớn hơn:", tuoi_a > tuoi_b)
print("A nhỏ hơn:", tuoi_a < tuoi_b)
print("Bằng tuổi:", tuoi_a == tuoi_b)

so_sach = int(input("Số sách: "))
suc_chua = int(input("Sức chứa: "))
thung_day = so_sach // suc_chua
sach_le = so_sach % suc_chua
print(thung_day, sach_le, sach_le > 0)

so_sach = 24
so_sach += 6
print(so_sach)
so_sach -= 3
print(so_sach)
so_sach *= 2
print(so_sach)

sach_le = so_sach
sach_le %= 5
so_sach //= 5
print(so_sach, sach_le)

diem = 100
diem += 20
print(diem)
diem -= 15
print(diem)
diem *= 2
print(diem)
diem /= 3
print(diem)
diem //= 2
print(diem)
diem %= 5
print(diem)

so_thung = input("Số thùng: ")
so_le = input("Số còn lại: ")
print(so_thung + so_le)

so_thung = int(input("Số thùng: "))
so_le = int(input("Số còn lại: "))
print(so_thung + so_le)

diem = 10
print(diem, type(diem))
diem += 3
print(diem, type(diem))
diem /= 2
print(diem, type(diem))
diem //= 2
print(diem, type(diem))

so_vo = int(input("Nhập số quyển vở: "))
suc_chua = int(input("Nhập sức chứa mỗi thùng: "))

thung_day = so_vo // suc_chua
vo_le = so_vo % suc_chua
can_them_thung = vo_le > 0

print("Số thùng đầy:", thung_day)
print("Số vở lẻ:", vo_le)
print("Cần thêm thùng:", can_them_thung)

so_trang = int(input("Nhập số trang: "))
don_gia = float(input("Nhập đơn giá mỗi trang (nghìn đồng): "))
tong_tien = so_trang * don_gia
print("Tổng tiền:", tong_tien, "nghìn đồng")