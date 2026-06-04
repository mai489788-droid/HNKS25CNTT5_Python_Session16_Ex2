# # Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
# yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# # Hàm tạo và cập nhật đơn thuốc cho ngày mới
# def update_prescription(old_prescription):
#     # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
#     new_prescription = old_prescription
#     # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
#     new_prescription[0].replace("Panadol", "Paracetamol")
#     # Thêm thuốc mới cho ngày hôm nay
#     new_prescription.append("Oresol")
#     return new_prescription
    
# # Hệ thống chạy cấp thuốc cho ngày hôm nay
# today_prescription = update_prescription(yesterday_prescription)
# print("Đơn thuốc hôm qua:", yesterday_prescription)
# print("Đơn thuốc hôm nay:", today_prescription)

# new_prescription.append("Oresol") làm thay đổi yesterday_prescription vì:
# chỉ tạo thêm 1 biến cùng tham chiếu lên list cũ
# tạo bản sao độc lập : dùng copy(), dùng slicing()
# lệnh replace() không có tác dụng vì là string, replace() tạo ra chuỗi rồi mới trả kqua
# cần sửa : gán lại giá trị cho phần tử tại vị trí index 0

# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol","Vitamin C","Amoxicillin"]


# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Tạo bản sao độc lập
    new_prescription = old_prescription.copy()
    # Đổi tên thuốc đầu tiên
    new_prescription[0] = "Paracetamol"
    # Thêm thuốc mới
    new_prescription.append("Oresol")
    return new_prescription

# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)