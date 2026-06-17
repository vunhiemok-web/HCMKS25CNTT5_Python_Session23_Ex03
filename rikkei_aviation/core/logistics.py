def display_flights_and_logistics(flights):
    """Hiển thị danh sách chuyến bay kèm thống kê hậu cần"""
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i, flight in enumerate(flights, 1):
        import math
        water_tanks = math.ceil(flight["passengers"] / 10)
        print(f"{i}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | "
              f"Số khách: {flight['passengers']} | Dự phòng: {water_tanks} thùng nước.")
    print()