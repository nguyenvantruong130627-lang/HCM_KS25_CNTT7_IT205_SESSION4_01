# Chức năng 1: Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn (số nguyên).
# Chức năng 2: Áp dụng các kiến thức đã học để tính số tiền giảm giá:
# Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền.
# Nếu hóa đơn dưới 500,000 VND: Không được giảm giá (Giảm 0%).
# Chức năng 3: Tính toán số tiền thực tế khách phải trả (Tổng tiền ban đầu 
# trừ đi số tiền giảm giá) và in kết quả ra màn hình.

price = int(input("Nhập giá tiền ban đầu: "));
price_after_count = price * 0.1 if price >= 500000 else 0
price = price - price_after_count
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print('Số tiền được giảm giá:',price_after_count  )
print("Tổng tiền khách phải trả:", price )