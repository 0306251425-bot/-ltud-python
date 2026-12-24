n = int(input())
co_so = False  
for i in range(1, n + 1):
    if i % 3 == 0:
        print(i, end=" ")
        co_so = True
if co_so == False:
    print("Khong co")