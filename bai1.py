print(" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")

for employee_number in range(1, 4):
    total_budget - 0
    print("Đang xu ly nhan vien so", employee_number)
    salary = int(input (" Nhập mức lương (VNĐ): "))
    total_budget = total_budget + salary
    
print (" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")

# Lỗi nằm ở vị trí đặt dòng code khởi tạo biến: total_budget = 0. Bạn đang đặt nó ở bên trong thân vòng lặp for.

# # Luồng
# Lần lặp 1:
# Máy tính tạo "chiếc hộp" total_budget và gán giá trị = 0.
# Nhập lương: salary = 5000.
# Cộng dồn: total_budget = 0 + 5000 = 5000. (Hợp lý).
# Lần lặp 2:
# Máy tính quay lên đầu vòng lặp và lại đọc thấy lệnh total_budget = 0. Lúc này, số tiền 5.000 vừa gom được ở bước trước bị xóa sạch và reset về 0!
# Nhập lương: salary = 8000.
# Cộng dồn: total_budget = 0 + 8000 = 8000. (Mất tiền của nhân viên 1).
# Lần lặp 3:
# Tiếp tục lặp lại bi kịch: total_budget lại bị reset về 0.
# Nhập lương: salary = 10000.
# Cộng dồn: total_budget = 0 + 10000 = 10000.

# Sửa
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
total_budget = 0

for employee_number in range(1, 4):
    print(f"Đang xử lý nhân viên số {employee_number}")
    salary = int(input("  Nhập mức lương (VNĐ): "))
    total_budget += salary

print(f"=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VNĐ")