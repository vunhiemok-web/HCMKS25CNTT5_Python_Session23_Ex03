from datetime import datetime, timedelta

def calculate_eta(flight_id: str, flights: list):
    """Tính thời gian hạ cánh dự kiến (ETA)"""
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    for flight in flights:
        if flight["flight_id"].upper() == flight_id.upper():
            try:
                depart_dt = datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")
                eta = depart_dt + timedelta(minutes=flight["duration_min"])
                
                print(f"-> Chuyến bay {flight_id} cất cánh lúc: {flight['depart_time']}")
                print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
                return
            except ValueError:
                print("Lỗi định dạng thời gian trong dữ liệu chuyến bay.")
                return
    print(f"Không tìm thấy chuyến bay với mã {flight_id}")