def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return int(gia_goc * 0.5)
    elif tuoi >= 60:
        return int(gia_goc * 0.7)
    else:
        return gia_goc
tuoi, gia_moi = int(input()), int(input())
print(tinh_gia_ve(tuoi))
print(tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi))