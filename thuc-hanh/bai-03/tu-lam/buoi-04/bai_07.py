thanh_vien = input().strip()
tra_phi = input().strip()
quan_tri = input().strip()

hop_le = {"True", "False"}

if thanh_vien not in hop_le or tra_phi not in hop_le or quan_tri not in hop_le:
    print("Dữ liệu không hợp lệ")
else:
    is_member = (thanh_vien == "True")
    is_paid = (tra_phi == "True")
    is_admin = (quan_tri == "True")
    
    if (is_member and is_paid) or is_admin:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")