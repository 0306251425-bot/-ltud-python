def la_so_chinh_phuong(n):
    return n >= 0 and int (  n**0.5) ** 2 == n
def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        print ("False") 
    if n in (2, 3, 5, 7):
        print ("True")
    return n % 2 != 0 and n % 3 != 0 and n % 5 != 0 and n % 7 != 0
n = int(input())
print ("La so chinh phuong n")
print ("La so nguyen to n")


    