import os

def create_log_directory():
    """Khởi tạo thư mục lưu trữ log"""
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    dir_name = "aviation_logs"
    
    if os.path.exists(dir_name):
        print(f"[SYSTEM] Thư mục '{dir_name}' đã tồn tại, bỏ qua bước khởi tạo.")
    else:
        try:
            os.mkdir(dir_name)
            print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
            print("[SYSTEM] Tạo thư mục thành công!")
        except Exception as e:
            print(f"[ERROR] Không thể tạo thư mục: {e}")