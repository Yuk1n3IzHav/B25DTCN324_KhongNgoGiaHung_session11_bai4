# Input: Menu lựa chọn, Mã sản phẩm, Số lượng mua, Số lượng nhập kho
# Output
    # Chức năng 1
        # Danh sách sản phẩm
        # Trạng thái tồn kho
    # Chức năng 2
        # Thông báo bán hàng thành công
        # Tổng tiền khách thanh toán
    # Chức năng 3
        # Thông báo nhập kho thành công 
    # Chức năng 4
        # Báo cáo doanh thu
        # Tổng doanh thu
        # Sản phẩm bán chạy nhất
    # Chức năng 5
        # Thông báo thoát chương trình


products = [
    {
        "product_code": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "stock": 20,
        "sold": 5
    },
    {
        "product_code": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "stock": 8,
        "sold": 3
    },
    {
        "product_code": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "stock": 3,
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

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:

        if len(products) == 0:
            print("Danh sách sản phẩm hiện đang trống.")

        else:
            print("\nDanh sách sản phẩm hiện tại:")

            stt = 1

            for product in products:

                if product["stock"] == 0:
                    status = "Hết hàng"
                elif product["stock"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{stt}. "
                    f"Mã SP: {product['product_code']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['stock']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

                stt += 1

    elif choice == 2:

        product_code = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        found = False

        for product in products:

            if product["product_code"] == product_code:

                found = True

                while True:

                    quantity = input(
                        "Nhập số lượng khách mua: "
                    )

                    try:
                        quantity = int(quantity)

                        if quantity <= 0:
                            print(
                                "Số lượng mua/Nhập kho không hợp lệ"
                            )
                            continue

                        break

                    except ValueError:
                        print(
                            "Số lượng mua/Nhập kho không hợp lệ"
                        )

                if quantity > product["stock"]:
                    print(
                        "Số lượng trong kho không đủ để bán"
                    )

                else:
                    product["stock"] -= quantity
                    product["sold"] += quantity

                    payment = quantity * product["price"]

                    print("Bán hàng thành công")
                    print(
                        "Khách cần thanh toán:",
                        payment
                    )

                break

        if not found:
            print(
                "Không tìm thấy sản phẩm cần bán/Nhập kho"
            )

    elif choice == 3:

        product_code = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        found = False

        for product in products:

            if product["product_code"] == product_code:

                found = True

                while True:

                    quantity = input(
                        "Nhập số lượng nhập thêm: "
                    )

                    try:
                        quantity = int(quantity)

                        if quantity <= 0:
                            print(
                                "Số lượng mua/Nhập kho không hợp lệ"
                            )
                            continue

                        break

                    except ValueError:
                        print(
                            "Số lượng mua/Nhập kho không hợp lệ"
                        )

                product["stock"] += quantity

                print("Nhập kho thành công")

                break

        if not found:
            print(
                "Không tìm thấy sản phẩm cần bán/Nhập kho"
            )

    elif choice == 4:

        total_revenue = 0
        max_sold = 0
        best_seller = ""

        has_sale = False

        for product in products:

            if product["sold"] > 0:
                has_sale = True
                break

        if not has_sale:
            print("Chưa có doanh thu phát sinh")

        else:

            print(
                "\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY ====="
            )

            stt = 1

            for product in products:

                revenue = (
                    product["price"] *
                    product["sold"]
                )

                total_revenue += revenue

                print(
                    f"{stt}. "
                    f"{product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]

                stt += 1

            print("\nTổng doanh thu:", total_revenue)
            print(
                "Sản phẩm bán chạy nhất:",
                best_seller
            )

    elif choice == 5:

        print("Thoát chương trình.")
        break