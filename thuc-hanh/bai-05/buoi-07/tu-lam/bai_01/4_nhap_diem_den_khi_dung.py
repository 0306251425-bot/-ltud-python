tong = 0
dem = 0
diem = float(input())  
while diem != -1:      
    if diem >= 0 and diem <= 10:
        tong = tong + diem
        dem = dem + 1
    diem = float(input())  
print(dem)
if dem == 0:
    print("Khong co")
else:
    trung_binh = tong / dem
    print(f"{trung_binh:.2f}")  