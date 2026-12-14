import math
def la_tam_giac(a, b, c):
    return min(a, b, c) > 0 and (a + b + c) > 2 * max(a, b, c)
def tinh_khu_dat(a, b, c):
    cv = a + b + c
    p = cv / 2
    return cv, math.sqrt(p * (p - a) * (p - b) * (p - c))
def tinh_so_cuon(chu_vi, do_dai_cuon=10):
    return math.ceil(chu_vi / do_dai_cuon)
a, b, c = float(input()), float(input()), float(input())
if not la_tam_giac(a, b, c):
    print("Không phải tam giác")
else:
    cv, dt = tinh_khu_dat(a, b, c)
    print(f"{cv:.2f}\n{dt:.2f}\n{tinh_so_cuon(cv)}")