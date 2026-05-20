print (" --- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):

    print(" --- Đang xử lý nhân viên số", employee_number, " --- ")
# Yêu cầu kế toán nhập dữ liệu
    working_days = int(input ("Nhập số ngày công trong tháng: "))
# Kiểm tra diều kiện
    if working_days == 0:
        print ("CANH BAO: Nhan vien nghi ca thang. Khong xet duyet thuong.")
    else :
        bonus_amount = working_days * 200000
        print("> Đã gui Email: Chúc mung nhan dược", bonus_amount, "VNĐ tien thưong!")
    print ("Đa hoan tat qua trình duyệt thưởng cho 3 nhân viên!")

    #  sai ở chỗ câu lệnh if cũ chưa có else nên luôn chạy vào lệnh if luôn đúng lên luôn gửi cho tất cả mọi người chúc mừng

