print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

# 1. PHÂN TÍCH LỖI:
# - Dò luồng thực thi khi nhập working_days = 0:
#   + Máy kiểm tra điều kiện: if working_days == 0. Vì 0 == 0 là True, máy nhảy vào thực hiện lệnh print("CẢNH BÁO: Nhân viên nghỉ cả tháng...").
#   + Thực hiện xong khối lệnh if, do không có lệnh ngăn chặn hay điều hướng, luồng chạy tự nhiên của Python sẽ tiếp tục đi thẳng xuống các câu lệnh tuần tự tiếp theo nằm phía dưới.
#   + Máy tính tiếp bonus_amount = 0 * 200000 = 0 và chạy tiếp lệnh print("-> Đã gửi Email: Chúc mừng nhận được 0 VNĐ...").
# - Tại sao hệ thống vẫn chạy xuống phần gửi email: Do câu lệnh if ở đây chỉ mang tính chất kiểm tra để in ra dòng cảnh báo chứ chưa hề có tác dụng can thiệp hay thay đổi luồng đi của vòng lặp. 
# - Vấn đề cấu trúc điều kiện trong vòng lặp: Code cũ đang viết theo dạng "tuần tự có điều kiện". Khối lệnh tính tiền và gửi email 
#   nằm hoàn toàn độc lập ở phía dưới cấu trúc if, không thuộc khối else hay bị chặn lại bởi từ khóa điều hướng vòng lặp nào, dẫn đến việc nhân viên nào cũng bị quét qua hai lệnh này.

# 2. SỬA LỖI: Sử dụng từ khóa continue để lập tức bỏ qua các lệnh phía dưới và nhảy sang lượt lặp tiếp theo
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue
        
    bonus_amount = working_days * 200000
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("-----------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")