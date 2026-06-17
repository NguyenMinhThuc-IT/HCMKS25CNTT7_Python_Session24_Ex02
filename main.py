# Hệ thống Thẻ thành viên Rikkei Coffee - Đã được chuẩn hóa thiết kế
class MemberCard:
    def __init__(self, customer_name: str, points: int = 0):
        self.customer_name = customer_name
        
        # Sử dụng thuộc tính private thông qua Name Mangling để bảo vệ dữ liệu
        self.__points = 0  
        
        # Đẩy qua setter để lọc dữ liệu ngay từ lúc khởi tạo card ban đầu
        self.points = points

    @property
    def points(self) -> int:
        """Getter: Cho phép thu ngân xem số điểm hiện tại (Chỉ đọc)."""
        return self.__points

    @points.setter
    def points(self, value: int) -> None:
        """Setter: Bộ lọc dữ liệu nghiêm ngặt trước khi cập nhật điểm."""
        # Kiểm tra điều kiện: Phải là số nguyên và phải lớn hơn hoặc bằng 0
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print(f"[LỖI] Dữ liệu điểm nhập vào '{value}' không hợp lệ! Giữ nguyên điểm cũ.")

    def add_points(self, amount: int) -> None:
        """Cộng thêm điểm tích lũy khi khách hàng phát sinh giao dịch mua sắm."""
        if isinstance(amount, int) and amount > 0:
            # Tái sử dụng cơ chế bảo vệ của setter
            self.points = self.__points + amount
            print(f">> Tích thành công {amount} điểm cho khách hàng {self.customer_name}.")
        else:
            print("[LỖI] Số điểm cộng thêm phải là số nguyên lớn hơn 0!")

    # SỬA LỖI 2: Chuyển thành Static Method, loại bỏ hoàn toàn tham số self dư thừa
    @staticmethod
    def is_eligible_for_voucher(bill_amount: float) -> bool:
        """Hàm tiện ích: Kiểm tra hóa đơn vãng lai bất kỳ có đủ điều kiện tặng Voucher không."""
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM CHỨNG HỆ THỐNG MỚI CHỐNG SAI LỆCH DỮ LIỆU ---
if __name__ == "__main__":
    print("======== HỆ THỐNG QUẢN LÝ THẺ THÀNH VIÊN RIKKEI COFFEE ========")

    # Khởi tạo thẻ thành viên hợp lệ ban đầu cho khách hàng
    card1 = MemberCard("Le Van C", 100)
    print(f"Khởi tạo thành công khách hàng: {card1.customer_name} | Điểm gốc: {card1.points}")

    print("\n[THỬ NGHIỆM BẪY LỖI 1] Thu ngân gõ nhầm gán điểm số âm (-50):")
    card1.points = -50  # Hệ thống sẽ chặn thông qua Setter

    print("\n[THỬ NGHIỆM BẪY LỖI 2] Thu ngân gõ nhầm gán điểm dạng chuỗi text ('một trăm'):")
    card1.points = "một trăm"  # Hệ thống chặn đứng, bảo vệ ứng dụng không bị sập (crash)

    # In kiểm tra xem điểm của khách có bị ảnh hưởng xấu sau các pha gõ nhầm không
    print(f"\n-> Kết quả sau kiểm duyệt - Điểm thực tế của {card1.customer_name}: {card1.points}")

    print("\n[THỬ NGHIỆM BẪY LỖI 3] Gọi hàm kiểm tra Voucher trực tiếp từ Class (Khách vãng lai):")
    # Thu ngân hoàn toàn có thể gọi trực tiếp từ tên Class mà không cần tạo object ảo
    bill_check_1 = MemberCard.is_eligible_for_voucher(250000)
    bill_check_2 = MemberCard.is_eligible_for_voucher(120000)

    print(f"-> Hóa đơn 250,000 VNĐ có được tặng Voucher không? {bill_check_1}")
    print(f"-> Hóa đơn 120,000 VNĐ có được tặng Voucher không? {bill_check_2}")
    print("===============================================================")