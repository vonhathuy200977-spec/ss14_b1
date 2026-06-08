def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

result = calculate_final_price(100000, 0.1, 15000) + 5000
print (f"Khách hàng cần thanh toán: {result}")

# Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). 
# Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số discount
# Giá trị 0.1 đang được gán cho tham số shipping_fee
# hàm calculate_final_price không trả về kết quả số vậy nên không thể + dồn thêm 5000 ở trong biến
# order_total vậy nên gây lỗi typeerror
# Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là print(total) không trả về kết quả
# còn return thì có
# Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính xác thay vì gây lỗi
# bằng cách xem code của tôi.