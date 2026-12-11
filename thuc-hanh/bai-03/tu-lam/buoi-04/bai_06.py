try:
    a = float(input())
    b = float(input())
    c = float(input())
    
    if not (a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a)):
        print("Không hợp lệ")
    elif abs(a - b) < 1e-9 and abs(b - c) < 1e-9:
        print("Đều")
    else:
        # Kiểm tra vuông (cạnh huyền có thể ở bất kỳ vị trí nào)
        vuong = (
            abs(a**2 + b**2 - c**2) < 0.0001
            or abs(a**2 + c**2 - b**2) < 0.0001
            or abs(b**2 + c**2 - a**2) < 0.0001
        )
        # Kiểm tra cân
        can = (abs(a - b) < 1e-9) or (abs(a - c) < 1e-9) or (abs(b - c) < 1e-9)
        
        if vuong and can:
            print("Vuông cân")
        elif vuong:
            print("Vuông")
        elif can:
            print("Cân")
        else:
            print("Thường")
except ValueError:
    print("Cần nhập số")