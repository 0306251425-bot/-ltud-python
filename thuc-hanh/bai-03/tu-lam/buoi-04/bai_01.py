try:
    n = int(input())
    if n % 2 == 0:
        print ("Chẵn")
    else:
        print ("Lẽ")
except ValueError:
    print("Cần nhập số nguyên")
    