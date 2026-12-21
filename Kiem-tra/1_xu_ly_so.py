try:
    n = int (input("Nhap so nguyen duong n: "))
    if n < 100 or n > 900:
       print("Du lieu khong hop le!")
    else:
       hang_tram = n//100
       hang_chuc = (n / 10) %10
       hang_don_vi = n % 10 
       so_dao_nguoc = hang_don_vi % 10 + hang_chuc + hang_tram
       tong = hang_tram + hang_chuc + hang_don_vi
    print (so_dao_nguoc)
    print (tong)
    if n == so_dao_nguoc:
       print ("true")
    else:
       print ("false")
    if n == hang_tram**3 + hang_chuc**3 + hang_don_vi**3:
       print ("true")
    else:
       print ("false")
except ValueError:
   print("Du lieu khong hop le!")
   

    
