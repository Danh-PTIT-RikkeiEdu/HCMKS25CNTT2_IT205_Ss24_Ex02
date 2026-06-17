# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points = 0):
        self.customer_name = customer_name
        self.points = points  # Lỗ hổng 1: Thuộc tính public, không có kiểm duyệt
    # set lại thành private thay vì public


    @property
    def points(self):
        return self.__points  

    @points.setter
    def points(self, new_points: int):
        if not isinstance(new_points, int) or new_points <= 0:
            print("Dữ liệu điểm không hợp lệ!")
        else:
            self.__points = new_points          
    # Thêm kiểm duyệt số nguyên lớn hơn 0


    def add_points(self, amount):
        self.points += amount

    # Lỗ hổng 2: Hàm tiện ích nhưng lại bị ép phải dùng 'self'
    # def is_eligible_for_voucher(self, bill_amount):
    #     return bill_amount >= 200000
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# --- KỊCH BẢN THAO TÁC LỖI CỦA THU NGÂN ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50 
# card1.points = "một trăm" (Sẽ gây crash hệ thống nếu chạy)
# Thất thoát doanh thu

# 2. Thu ngân muốn kiểm tra nhanh một hóa đơn 250k có được tặng voucher không
# Phải gọi qua object card1 (rất vô lý vì hóa đơn này của một khách vãng lai)
result = MemberCard.is_eligible_for_voucher(250000) 

# Nếu thu ngân cố tình gọi trực tiếp từ Class sẽ bị lỗi TypeError:
# MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")