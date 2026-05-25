# 1. Phân tích Input / OutputDữ liệu đầu vào (Input):
# Lựa chọn chức năng từ menu: Kiểu chuỗi (str), ví dụ: "1", "2", "a", "5".
# Mã đơn hàng khi thêm hoặc xóa: Kiểu chuỗi (str), ví dụ: "   ge004 ", "GE999".Dữ liệu lưu trữ nội bộ:
# Danh sách đơn hàng: Kiểu dữ liệu mảng danh sách (list chứa các phần tử str),
#  khởi tạo ban đầu: order_list = ["GE001", "GE002", "GE003"]
# .Dữ liệu đầu ra (Output):Giao diện Menu điều khiển.Thông báo trạng thái hệ thống:
#  Danh sách đơn hàng, thông báo lỗi khi nhập sai, thông báo khi xóa/thêm thành công hoặc thất bại.2.
#  Đề xuất giải pháp kỹ thuậtVòng lặp chính: Sử dụng vòng lặp vô hạn while True để giữ chương trình luôn chạy cho đến khi người dùng chủ động chọn chức năng 4 (Thoát).
# Chuẩn hóa dữ liệu đơn hàng: Để giải quyết Bẫy 1, mọi mã đơn hàng do người dùng nhập vào (khi thêm hoặc xóa) đều được xử lý qua hai phương thức:.strip(): 
# Xóa khoảng trắng thừa ở hai đầu chuỗi..upper(): Chuyển toàn bộ ký tự thành chữ in hoa.

# Khởi tạo order_list = ["GE001", "GE002", "GE003"]

# BẮT ĐẦU VÒNG LẶP (Vô hạn)
#     Hiển thị giao diện MENU (4 chức năng)
#     NHẬP user_choice
    
#     NẾU user_choice == "1" THÌ:
#         NẾU độ dài order_list == 0 THÌ:
#             HIỂN THỊ "Danh sách đơn hàng hiện đang trống."
#         NGƯỢC LẠI:
#             HIỂN THỊ "Danh sách đơn hàng hiện tại:"
#             DUYỆT QUA từng phần tử trong order_list (kèm số thứ tự i):
#                 HIỂN THỊ i. Mã_đơn_hàng
                
#     NẾU user_choice == "2" THÌ:
#         NHẬP new_order
#         new_order = Chuẩn_hóa(new_order) -> Xóa khoảng trắng, chuyển IN HOA
#         Thêm new_order vào cuối order_list
#         HIỂN THỊ "Thêm thành công!"
        
#     NẾU user_choice == "3" THÌ:
#         NHẬP target_order
#         target_order = Chuẩn_hóa(target_order) -> Xóa khoảng trắng, chuyển IN HOA
#         NẾU target_order CÓ TRONG order_list THÌ:
#             Xóa target_order khỏi order_list
#             HIỂN THỊ "Xóa đơn hàng thành công!"
#         NGƯỢC LẠI:
#             HIỂN THỊ "Không tìm thấy mã đơn hàng cần xóa!"
            
#     NẾU user_choice == "4" THÌ:
#         HIỂN THỊ "Thoát chương trình."
#         DỪNG VÒNG LẶP (Thoát)
        
#     NGƯỢC LẠI (user_choice không hợp lệ):
#         HIỂN THỊ "Lựa chọn không hợp lệ, vui lòng nhập lại!"
# KẾT THÚC VÒNG LẶP

# Khởi tạo danh sách đơn hàng ban đầu theo bối cảnh hệ thống
order_list = ["GE001", "GE002", "GE003"]

# Vòng lặp chính điều khiển chương trình quản lý đơn hàng
while True:
    # Hiển thị giao diện Menu chức năng
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("==================================================")
    
    # Nhận lựa chọn từ nhân viên vận hành
    user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # --- CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH ĐƠN HÀNG ---
    if user_choice == "1":
        if len(order_list) == 0:
            print("\nDanh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            # Sử dụng enumerate để tự động đánh số thứ tự từ 1
            for index, order_code in enumerate(order_list, start=1):
                print(f"{index}. {order_code}")
                
    # --- CHỨC NĂNG 2: THÊM ĐƠN HÀNG MỚI ---
    elif user_choice == "2":
        raw_input = input("\nNhập mã đơn hàng mới: ")
        # BẪY 1: Chuẩn hóa dữ liệu đầu vào (Xóa khoảng trắng 2 đầu và chuyển thành chữ hoa)
        new_order = raw_input.strip().upper()
        
        if new_order == "":
            print("Mã đơn hàng không được để trống!")
        else:
            order_list.append(new_order)
            print(f"Đã thêm thành công đơn hàng: {new_order}")
            
    # --- CHỨC NĂNG 3: XÓA ĐƠN HÀNG THEO MÃ ---
    elif user_choice == "3":
        raw_input = input("\nNhập mã đơn hàng cần xóa: ")
        # BẪY 1: Chuẩn hóa dữ liệu đầu vào trước khi tìm kiếm xóa
        delete_order = raw_input.strip().upper()
        
        # BẪY 2: Kiểm tra sự tồn tại của mã đơn hàng trong danh sách
        if delete_order in order_list:
            order_list.remove(delete_order)
            print(f"Đã xóa thành công đơn hàng: {delete_order}")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
            
    # --- CHỨC NĂNG 4: THOÁT CHƯƠNG TRÌNH ---
    elif user_choice == "4":
        print("\nThoát chương trình.")
        break  # Bẻ gãy vòng lặp để dừng chương trình hoàn toàn
        
    # --- BẪY 3: XỬ LÝ LỰA CHỌN MENU KHÔNG HỢP LỆ ---
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
