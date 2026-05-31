product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    if choice == 1:
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, start=1):
                qty = prod["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                      f"Giá: {prod['price']} | Tồn kho: {qty} | Đã bán: {prod['sold']} | Trạng thái: {status}")
                
    elif choice == 2:
        raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
        product_id = raw_id.strip().upper()
        target_product = None
        for prod in product_list:
            if prod["product_id"] == product_id:
                target_product = prod
                break
        if target_product is None:
            print("Không tìm thấy sản phẩm cần bán")
            continue
            
        raw_buy_qty = input("Nhập số lượng khách mua: ").strip()
        if not (raw_buy_qty.isdigit() and int(raw_buy_qty) > 0):
            print("Số lượng mua không hợp lệ")
            continue
            
        buy_qty = int(raw_buy_qty)
        if buy_qty > target_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        target_product["quantity"] -= buy_qty
        target_product["sold"] += buy_qty
        total_payment = buy_qty * target_product["price"]
        
        print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {total_payment} VND")
        
    elif choice == 3:
        raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        product_id = raw_id.strip().upper()
        
        target_product = None
        for prod in product_list:
            if prod["product_id"] == product_id:
                target_product = prod
                break
                
        if target_product is None:
            print("Không tìm thấy sản phẩm cần Nhập kho")
            continue
            
        raw_restock_qty = input("Nhập số lượng nhập thêm: ").strip()
        if not (raw_restock_qty.isdigit() and int(raw_restock_qty) > 0):
            print("Số lượng Nhập kho không hợp lệ")
            continue
            
        restock_qty = int(raw_restock_qty)
        target_product["quantity"] += restock_qty
        print(f"Đã cập nhật kho thành công! Tồn kho hiện tại của {target_product['product_name']} là: {target_product['quantity']}")
        
    elif choice == 4:
        total_all_sold = sum(prod["sold"] for prod in product_list)
        
        if total_all_sold == 0:
            print("Chưa có doanh thu phát sinh.")
            continue
            
        print("\n ===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        total_revenue = 0
        max_sold = -1
        best_seller = ""
        
        for index, prod in enumerate(product_list, start=1):
            product_revenue = prod["price"] * prod["sold"]
            total_revenue += product_revenue
            
            if prod["sold"] > max_sold:
                max_sold = prod["sold"]
                best_seller = prod["product_name"]
                
            print(f"{index}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {product_revenue}")
            
        print("-" * 40)
        print(f"Tổng doanh thu: {total_revenue}")
        print(f"Sản phẩm bán chạy nhất: {best_seller}")
        
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')