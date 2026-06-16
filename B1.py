# Hệ thống quản lý hóa đơn Rikkei Coffee
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Lỗ hổng 1: Thuộc tính public dễ bị sửa đổi

    # Phương thức thêm tiền món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    # Tính tổng tiền khách phải trả (đã cộng VAT)
    def calculate_final_bill(self):
        return self.total_amount + (self.total_amount * self.vat_rate)

    @classmethod
    # Lỗ hổng 2: Dùng Instance Method để thay đổi Class Attribute
    def update_vat_rate(self, new_rate):
        self.vat_rate = new_rate

# --- KỊCH BẢN TẤN CÔNG & LỖI HỆ THỐNG ---

# Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000) # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000) # Bàn 2 gọi Trà đào

# # 1. Nhân viên gian lận tự gán đè tổng tiền của Bàn 1 về 0 để ăn trộm tiền
# order_table1.total_amount = 0

CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.total_amount} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")