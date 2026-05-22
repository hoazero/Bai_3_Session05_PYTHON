#  PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# - Input: room_count, row_count, seat_count (Kiểu số nguyên - int).
# - Output: Sơ đồ ma trận hình chữ nhật bằng ký tự '*' hoặc thông báo lỗi tương ứng.
# - Mô tả luồng chương trình:
#     1. Nhập room_count. Nếu <= 0 -> Báo lỗi -> Kết thúc chương trình.
#     2. Chạy vòng lặp qua từng phòng: Nhập row_count và seat_count.
#     3. Kiểm tra điều kiện từng phòng:
#        - Nếu số hàng hoặc số ghế <= 0 -> Báo lỗi -> Dùng 'continue' qua phòng sau.
#        - Nếu số hàng hoặc số ghế > 10 -> Báo lỗi -> Dùng 'break' dừng chương trình.
#     4. Nếu hợp lệ, dùng vòng lặp lồng nhau (vòng ngoài duyệt hàng, vòng trong duyệt 
#        ghế) để in chuỗi dấu '*' tạo thành sơ đồ chỗ ngồi của phòng.


room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    for room_index in range(1, room_count + 1):
        print(f"\n--- Nhập dữ liệu cho phòng {room_index} ---")
        
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))
        
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue  
            
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break  
            
        print(f"Sơ đồ chỗ ngồi phòng {room_index}:")
        
        for i in range(row_count):    
            for j in range(seat_count):  
                print("*", end="")        
            print()   