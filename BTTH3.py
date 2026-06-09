available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_SEATS = 50


def calculate_ticket_cost(quantity: int, ticket_class: int) -> float:

    if ticket_class == 1:        # Economy
        base_cost = BASE_PRICE * quantity
    elif ticket_class == 2:      # Business
        base_cost = BASE_PRICE * 1.5 * quantity
    else:
        return 0.0
    
    service_fee = base_cost * 0.05
    total_cost = base_cost + service_fee
    return total_cost


def process_booking(quantity: int, ticket_class: int, total_cost: float) -> bool:
    """Xử lý logic đặt vé và cập nhật trạng thái chuyến bay"""
    global available_seats, flight_revenue
    
    if quantity <= 0 or available_seats < quantity:
        return False
    
    # Cập nhật trạng thái
    available_seats -= quantity
    flight_revenue += total_cost
    return True


def process_cancellation(quantity: int) -> float:
    """Xử lý hủy vé và hoàn tiền"""
    global available_seats, flight_revenue
    
    if quantity <= 0 or available_seats + quantity > MAX_SEATS:
        return 0.0
    
    # Hoàn 80% giá vé cơ bản cho mỗi vé, không hoàn phí dịch vụ
    refund_per_ticket = BASE_PRICE * 0.8
    total_refund = refund_per_ticket * quantity
    
    # Cập nhật trạng thái
    available_seats += quantity
    flight_revenue -= (BASE_PRICE * quantity)  # Chỉ trừ lại phần vé cơ bản đã ghi nhận
    
    return total_refund


def display_flight_status():
    """Hàm hiển thị tình trạng chuyến bay hiện tại"""
    """
    Docstring: In báo cáo tình trạng chuyến bay VN2026
    Hiển thị sức chứa, ghế đã đặt, ghế trống và tổng doanh thu.
    """
    booked_seats = MAX_SEATS - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


def main():
    global available_seats, flight_revenue
    
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            try:
                quantity = int(input("Nhập số lượng vé: "))
                if quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0!")
                    continue
                
                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if ticket_class not in [1, 2]:
                    print("Hạng vé không hợp lệ! Vui lòng chọn 1 hoặc 2.")
                    continue
                
                total_cost = calculate_ticket_cost(quantity, ticket_class)
                if total_cost == 0:
                    continue
                
                # Hiển thị xác nhận
                if ticket_class == 1:
                    class_name = "Economy"
                    base_per_ticket = BASE_PRICE
                else:
                    class_name = "Business"
                    base_per_ticket = BASE_PRICE * 1.5
                
                print(f"-> Xác nhận đặt chỗ:")
                print(f"Số lượng: {quantity} | Hạng: {class_name}")
                print(f"Tạm tính: ${base_per_ticket * quantity:.1f}")
                print(f"Phí dịch vụ (5%): ${total_cost - base_per_ticket * quantity:.1f}")
                print(f"Tổng thanh toán: ${total_cost:.1f}")
                
                # Xử lý đặt vé
                if process_booking(quantity, ticket_class, total_cost):
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
                else:
                    print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
                    
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ!")
                
        elif choice == "2":
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                if quantity <= 0:
                    print("Số lượng vé phải lớn hơn 0!")
                    continue
                
                refund = process_cancellation(quantity)
                if refund > 0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
                else:
                    print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ!")
                
        elif choice == "3":
            display_flight_status()
            
        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng SkyBooking System. Hẹn gặp lại!")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


# Chạy chương trình
if __name__ == "__main__":
    main()