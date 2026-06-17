def check_duplicate_id(flight_id: str, flight_list: list) -> bool:
    """Kiểm tra mã chuyến bay đã tồn tại chưa"""
    flight_id = flight_id.strip().upper()
    return any(f["flight_id"].upper() == flight_id for f in flight_list)

def add_new_flight(flights: list):
    """Tiếp nhận chuyến bay mới"""
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    try:
        flight_id = input("Nhập mã chuyến bay: ").strip().upper()
        
        if check_duplicate_id(flight_id, flights):
            print(f">> LỖI: Mã chuyến bay {flight_id} đã tồn tại!")
            return
        
        passengers = int(input("Nhập số lượng hành khách: "))
        depart_time = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
        duration_min = int(input("Nhập số phút bay: "))
        
        from datetime import datetime
        datetime.strptime(depart_time, "%Y-%m-%d %H:%M:%S")
        
        new_flight = {
            "flight_id": flight_id,
            "passengers": passengers,
            "depart_time": depart_time,
            "duration_min": duration_min
        }
        
        flights.append(new_flight)
        print(f">> Thêm chuyến bay {flight_id} thành công!")
        
    except ValueError as e:
        if "time data" in str(e) or "invalid literal" in str(e).lower():
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        else:
            print("Dữ liệu nhập vào không hợp lệ. Vui lòng thử lại.")
    except Exception as e:
        print(f"Lỗi không xác định: {e}")