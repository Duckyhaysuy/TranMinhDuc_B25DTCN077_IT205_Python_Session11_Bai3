# Danh sách sản phẩm ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            index = 1

            for product in product_list:
                print(
                    str(index) +
                    ". Mã SP: " + product["product_id"] +
                    " | Tên: " + product["product_name"] +
                    " | Giá: " + str(product["price"]) +
                    " | Số lượng: " + str(product["quantity"])
                )

                index += 1

    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")
        price = input("Nhập giá sản phẩm: ")
        quantity = input("Nhập số lượng sản phẩm: ")

        product_id = product_id.strip().upper()

        is_duplicate = False

        for product in product_list:
            if product["product_id"] == product_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue

        if price.isdigit() == False or int(price) <= 0:
            print("Giá không hợp lệ")
            continue

        if quantity.isdigit() == False or int(quantity) <= 0:
            print("Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": int(price),
            "quantity": int(quantity)
        }
        product_list.append(new_product)

        print("Thêm sản phẩm thành công")

    elif choice == 3:
        update_id = input("Nhập mã sản phẩm cần cập nhật: ")
        update_id = update_id.strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == update_id:
                found_product = product
                break

        if found_product == None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            new_name = input("Nhập tên sản phẩm mới: ")
            new_price = input("Nhập giá sản phẩm mới: ")
            new_quantity = input("Nhập số lượng mới: ")

            if new_price.isdigit() == False or int(new_price) <= 0:
                print("Giá không hợp lệ")
                continue

            if new_quantity.isdigit() == False or int(new_quantity) <= 0:
                print("Số lượng không hợp lệ")
                continue

            found_product["product_name"] = new_name
            found_product["price"] = int(new_price)
            found_product["quantity"] = int(new_quantity)

            print("Cập nhật sản phẩm thành công")

    elif choice == 4:
        delete_id = input("Nhập mã sản phẩm cần xóa: ")
        delete_id = delete_id.strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == delete_id:
                found_product = product
                break

        if found_product == None:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.remove(found_product)
            print("Xóa sản phẩm thành công")

    elif choice == 5:
        print("Thoát chương trình.")
        break