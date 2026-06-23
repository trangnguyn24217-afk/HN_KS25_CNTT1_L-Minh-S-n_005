from tabulate import tabulate

class Booking:
    def __init__(self, id, customer_name, room_number, room_price, nights, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.room_number = room_number
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount
        self.total_rent = 0
        self.rent_type = ""
        
        # Tự động tính toán khi tạo object
        self.calculate_total_rent()
        self.classify_rent()
    
    def calculate_total_rent(self):
        self.total_rent = (self.room_price * self.nights) + self.service_fee - self.discount
        
        if self.total_rent < 0:
            self.total_rent = 0
    
    def classify_rent(self):
        if self.total_rent < 1000000:
            self.rent_type = "Tiết kiệm"
        elif self.total_rent < 3000000:
            self.rent_type = "Tiêu chuẩn"
        elif self.total_rent < 7000000:
            self.rent_type = "Cao cấp"
        else:
            self.rent_type = "VIP"
    
    def update_booking(self, room_price, nights, service_fee, discount):
        """Cập nhật thông tin đặt phòng"""
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount
        self.calculate_total_rent()
        self.classify_rent()


class BookingManager:
    """Class để quản lý danh sách đặt phòng"""
    
    def __init__(self):
        self.bookings = []
    
    def add_booking(self, booking):
        """Thêm đặt phòng vào danh sách"""
        self.bookings.append(booking)
    
    def show_all(self):
        """Hiển thị danh sách đặt phòng dưới dạng bảng"""
        if not self.bookings:
            print("\nDanh sách đặt phòng đang rỗng!")
            return
        
        # Chuẩn bị dữ liệu cho bảng
        table_data = []
        for booking in self.bookings:
            table_data.append([
                booking.id,
                booking.customer_name,
                booking.room_number,
                f"{booking.room_price:,}",
                booking.nights,
                f"{booking.service_fee:,}",
                f"{booking.discount:,}",
                f"{booking.total_rent:,}",
                booking.rent_type
            ])
        
        # Hiển thị bảng
        headers = ["Mã ĐP", "Họ Tên", "Phòng", "Giá/Đêm", "Đêm", "Phụ Phí", "Giảm Giá", "Tổng Tiền", "Phân Loại"]
        print("\n" + "="*150)
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        print("="*150 + "\n")
    
    def find_booking_by_id(self, booking_id):
        """Tìm đặt phòng theo mã"""
        for booking in self.bookings:
            if booking.id == booking_id:
                return booking
        return None
    
    def is_id_exists(self, booking_id):
        """Kiểm tra mã đặt phòng đã tồn tại hay chưa"""
        return self.find_booking_by_id(booking_id) is not None
    
    def update_booking(self, booking_id):
        """Cập nhật thông tin đặt phòng"""
        booking = self.find_booking_by_id(booking_id)
        
        if booking is None:
            print("Không tìm thấy đặt phòng cần cập nhật!")
            return
        
        print(f"\nCập nhật đặt phòng: {booking_id}")
        print("-" * 50)
        
        # Cập nhật giá phòng
        while True:
            try:
                room_price = float(input("Nhập giá phòng một đêm (VND): "))
                if room_price < 0:
                    print("Giá phòng phải lớn hơn hoặc bằng 0!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        # Cập nhật số đêm
        while True:
            try:
                nights = int(input("Nhập số đêm thuê (1-365): "))
                if nights < 1 or nights > 365:
                    print("Số đêm phải từ 1 đến 365!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
        
        # Cập nhật phụ phí
        while True:
            try:
                service_fee = float(input("Nhập phụ phí dịch vụ (VND): "))
                if service_fee < 0:
                    print("Phụ phí không được âm!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        # Cập nhật giảm giá
        while True:
            try:
                discount = float(input("Nhập giảm giá (VND): "))
                if discount < 0:
                    print("Giảm giá không được âm!")
                    continue
                break
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        
        booking.update_booking(room_price, nights, service_fee, discount)
        print("Cập nhật đặt phòng thành công!")
    
    def delete_booking(self, booking_id):
        booking = self.find_booking_by_id(booking_id)
        
        if booking is None:
            print("Không tìm thấy đặt phòng cần xóa!")
            return
        
        # Xác nhận xóa
        while True:
            confirm = input(f"Bạn có chắc muốn xóa đặt phòng {booking_id} không? (Y/N): ").strip().upper()
            
            if confirm == "Y":
                self.bookings.remove(booking)
                print("Xóa đặt phòng thành công!")
                break
            elif confirm == "N":
                print("Đã hủy thao tác xóa!")
                break
            else:
                print("Lựa chọn không hợp lệ! Vui lòng nhập Y hoặc N.")
    
    def search_booking(self, keyword):
        """Tìm kiếm đặt phòng theo tên khách hàng hoặc số phòng (không phân biệt chữ hoa/thường)"""
        keyword = keyword.lower().strip()
        results = []
        
        for booking in self.bookings:
            if (keyword in booking.customer_name.lower() or 
                keyword in str(booking.room_number).lower()):
                results.append(booking)
        
        if not results:
            print("Không tìm thấy đặt phòng phù hợp!")
            return
        
        # Hiển thị kết quả tìm kiếm
        table_data = []
        for booking in results:
            table_data.append([
                booking.id,
                booking.customer_name,
                booking.room_number,
                f"{booking.room_price:,}",
                booking.nights,
                f"{booking.service_fee:,}",
                f"{booking.discount:,}",
                f"{booking.total_rent:,}",
                booking.rent_type
            ])
        
        headers = ["Mã ĐP", "Họ Tên", "Phòng", "Giá/Đêm", "Đêm", "Phụ Phí", "Giảm Giá", "Tổng Tiền", "Phân Loại"]
        print("\n" + "="*150)
        print(f"Kết quả tìm kiếm cho: '{keyword}'")
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        print("="*150 + "\n")


def input_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Giá trị phải lớn hơn hoặc bằng {min_val}!")
                continue
            if max_val is not None and value > max_val:
                print(f"Giá trị phải nhỏ hơn hoặc bằng {max_val}!")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số nguyên hợp lệ!")


def input_float(prompt, min_val=None):
    while True:
        try:
            value = float(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Giá trị phải lớn hơn hoặc bằng {min_val}!")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")


def input_string(prompt, empty_allowed=False):
    while True:
        value = input(prompt).strip()
        if not value and not empty_allowed:
            print("Trường này không được để trống!")
            continue
        return value


def display_menu():
    print("\n" + "="*40)
    print("      MENU QUẢN LÝ ĐẶT PHÒNG")
    print("="*40)
    print("1. Hiển thị danh sách đặt phòng")
    print("2. Thêm đặt phòng mới")
    print("3. Cập nhật đặt phòng")
    print("4. Xóa đặt phòng")
    print("5. Tìm kiếm đặt phòng")
    print("6. Thoát")
    print("="*40)


def add_new_booking(manager):
    print("\n--- Thêm Đặt Phòng Mới ---")
    
    # Nhập mã đặt phòng
    while True:
        booking_id = input_string("Nhập mã đặt phòng: ", empty_allowed=False)
        
        if manager.is_id_exists(booking_id):
            print("Mã đặt phòng đã tồn tại! Vui lòng nhập mã khác.")
            continue
        break
    # Nhập họ tên
    customer_name = input_string("Nhập họ tên khách hàng: ", empty_allowed=False)
    # Nhập số phòng
    room_number = input_string("Nhập số phòng: ", empty_allowed=False)
    # Nhập giá phòng
    room_price = input_float("Nhập giá phòng một đêm (VND): ", min_val=0)
    # Nhập số đêm
    nights = input_int("Nhập số đêm thuê (1-365): ", min_val=1, max_val=365)
    # Nhập phụ phí
    service_fee = input_float("Nhập phụ phí dịch vụ (VND): ", min_val=0)
    # Nhập giảm giá
    discount = input_float("Nhập giảm giá (VND): ", min_val=0)
    # Tạo object Booking và thêm vào danh sách
    booking = Booking(booking_id, customer_name, room_number, room_price, nights, service_fee, discount)
    manager.add_booking(booking)
    print("\nThêm đặt phòng thành công!")

def main():
    manager = BookingManager()
    
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            manager.show_all()
        
        elif choice == "2":
            add_new_booking(manager)
        
        elif choice == "3":
            if not manager.bookings:
                print("Danh sách đặt phòng đang rỗng!")
            else:
                booking_id = input("Nhập mã đặt phòng cần cập nhật: ").strip()
                manager.update_booking(booking_id)
        
        elif choice == "4":
            if not manager.bookings:
                print("Danh sách đặt phòng đang rỗng!")
            else:
                booking_id = input("Nhập mã đặt phòng cần xóa: ").strip()
                manager.delete_booking(booking_id)
        
        elif choice == "5":
            if not manager.bookings:
                print("Danh sách đặt phòng đang rỗng!")
            else:
                keyword = input("Nhập từ khóa tìm kiếm (tên hoặc số phòng): ")
                manager.search_booking(keyword)
        
        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý đặt phòng khách sạn!")
            break
        
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()