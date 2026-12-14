def phan_tich_lo_hang(tong_so, so_loi):
    ty_le = (so_loi / tong_so) * 100
    return tong_so - so_loi, ty_le, ty_le <= 5
so_dat, ty_le, dat = phan_tich_lo_hang(int(input()), int(input()))
print(so_dat)
print(f"{ty_le:.2f}%")
print("Đạt yêu cầu" if dat else "Không đạt yêu cầu")








   
  



    

