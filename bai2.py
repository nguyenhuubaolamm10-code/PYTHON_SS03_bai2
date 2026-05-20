print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

so_nv = 1

while so_nv <= 3:
    print("--- Đang xử lý nhân viên số", so_nv, "---")

    ngay = int(input("Nhập số ngày công trong tháng: "))

    tien = ngay * 200000

    if ngay <= 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
    else:
        print("-> Đã gửi Email: Chúc mừng nhận được", tien, "VNĐ tiền thưởng!")

    print("--------------\n")

    so_nv += 1

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")
