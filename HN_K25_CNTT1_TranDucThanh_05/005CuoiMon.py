from abc import ABC, abstractmethod

class Booking(ABC):
    def __init__(self, id, customer_name, room_number, room_price, nights, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.room_number = room_number
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount

    def calculate_total_rent(self):
        total = self.room_price * self.nights + self.service_fee - self.discount
        return max(total, 0)

    def classify_rent(self):
        total = self.calculate_total_rent()
        if total > 7000000:
            return 'VIP'
        elif total > 3000000:
            return 'Cao cấp'
        elif total > 1000000:
            return 'Tiêu chuẩn'
        else:
            return 'Tiết kiệm'

    def display_room(self):
        print('=== Thông tin đặt phòng ===')
        print(f'Mã đặt phòng: {self.id}')
        print(f'Họ tên khách hàng: {self.customer_name}')
        print(f'Số phòng: {self.room_number}')
        print(f'Giá phòng một đêm: {self.room_price:,} VNĐ')
        print(f'Số đêm thuê: {self.nights}')
        print(f'Phụ phí dịch vụ: {self.service_fee:,} VNĐ')
        print(f'Giảm giá: {self.discount:,} VNĐ')
        print(f'Tổng tiền thuê: {self.calculate_total_rent():,} VNĐ')
        print(f'Phân loại tiền thuê: {self.classify_rent()}')
        print('=============================')


class BookingManager:
    def __init__(self):
        self.bookings = []

    def show_room(self):
        if not self.bookings:
            print('Danh sách phòng trống!')
            return
        for booking in self.bookings:
            booking.display_room()

    def add_room(self):
        new_id = input("Nhập vào ID phòng: ").strip().upper()
        if any(b.id == new_id for b in self.bookings):
            print('ID đã tồn tại!')
            return
        if not new_id:
            print('ID không được để trống!')
            return

        new_customer_name = input('Nhập tên khách hàng: ').strip()
        if not new_customer_name:
            print('Tên khách hàng không được để trống!')
            return

        try:
            new_room_number = int(input('Nhập số phòng: '))
            new_room_price = float(input('Nhập giá phòng 1 đêm: '))
            new_nights = int(input('Nhập số đêm thuê: '))
            new_service_fee = float(input('Nhập phụ phí dịch vụ: '))
            new_discount = float(input('Nhập giảm giá: '))
        except ValueError:
            print('Giá trị nhập không hợp lệ!')
            return

        if new_room_price < 0 or new_nights <= 0 or new_service_fee < 0 or new_discount < 0:
            print('Giá trị nhập không hợp lệ!')
            return

        new_booking = Booking(new_id, new_customer_name, new_room_number, new_room_price, new_nights, new_service_fee, new_discount)
        self.bookings.append(new_booking)
        print('Thêm phòng thành công!')

    def update_room(self):
        id_update = input('Nhập mã đặt phòng cần cập nhật: ').strip().upper()
        for booking in self.bookings:
            if booking.id == id_update:
                print('Nhập thông tin mới (bỏ trống nếu không thay đổi):')
                new_name = input(f'Tên khách hàng ({booking.customer_name}): ').strip()
                new_room = input(f'Số phòng ({booking.room_number}): ').strip()
                new_price = input(f'Giá phòng 1 đêm ({booking.room_price}): ').strip()
                new_nights = input(f'Số đêm thuê ({booking.nights}): ').strip()
                new_fee = input(f'Phụ phí dịch vụ ({booking.service_fee}): ').strip()
                new_discount = input(f'Giảm giá ({booking.discount}): ').strip()

                if new_name:
                    booking.customer_name = new_name
                if new_room:
                    booking.room_number = int(new_room)
                if new_price:
                    booking.room_price = float(new_price)
                if new_nights:
                    booking.nights = int(new_nights)
                if new_fee:
                    booking.service_fee = float(new_fee)
                if new_discount:
                    booking.discount = float(new_discount)

                print('Cập nhật thành công!')
                return
        print('Không tìm thấy mã đặt phòng!')

    def delete_room(self):
        id_delete = input('Nhập mã đặt phòng cần xóa: ').strip().upper()
        for booking in self.bookings:
            if booking.id == id_delete:
                confirm = input('Bạn có chắc muốn xóa? (Y/N): ').strip().upper()
                if confirm == 'Y':
                    self.bookings.remove(booking)
                    print('Xóa thành công!')
                else:
                    print('Hủy thao tác xóa.')
                return
        print('Không tìm thấy mã đặt phòng!')

    def search_room(self):
        keyword = input('Nhập từ khóa tìm kiếm: ').strip().lower()
        results = [b for b in self.bookings if keyword in b.customer_name.lower() or keyword in b.id.lower()]
        if not results:
            print('Không tìm thấy kết quả phù hợp!')
        else:
            print(f'Tìm thấy {len(results)} kết quả:')
            for b in results:
                b.display_room()


def main():
    manager = BookingManager()
    while True:
        print("""
        ================ MENU ================
        1. Hiển thị danh sách đặt phòng
        2. Thêm đặt phòng mới
        3. Cập nhật đặt phòng
        4. Xóa đặt phòng
        5. Tìm kiếm đặt phòng
        6. Thoát
        =====================================
        """)
        choice = input('Nhập lựa chọn của bạn: ').strip()
        if choice == '1':
            manager.show_room()
        elif choice == '2':
            manager.add_room()
        elif choice == '3':
            manager.update_room()
        elif choice == '4':
            manager.delete_room()
        elif choice == '5':
            manager.search_room()
        elif choice == '6':
            print('Thoát chương trình...')
            break
        else:
            print('Lựa chọn không hợp lệ!')


if __name__ == "__main__":
    main()
