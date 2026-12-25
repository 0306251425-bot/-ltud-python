n = int(input("nhap so luong phan tu n (n > 0): "))
m = int(input("Nhap so muc tieu m: "))
ds = [int(input()) for _ in range(n)]
gan_nhat = min(ds, key=lambda v: abs(v - m))
print(gan_nhat, end=" ")
