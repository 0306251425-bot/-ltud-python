n = int(input("Nhap n(1 - 20) : "))
if 1 <= n <= 20:
    ds_f = map(lambda c: c * 9 / 5 + 32, range(1, n + 1))
    for stt, f in enumerate(ds_f, start=1):
        print(f"{stt} {f:.1f}")
else:
    print ("Vui long nhap so tu 1 - 20")
