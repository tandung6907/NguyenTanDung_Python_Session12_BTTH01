cart_items = [
    {
        "id"        : "P001",
        "name"      : "Dien thoai Iphone 15",
        "number"    : 1,
        "price"     : 25_000_000
    },
    {
        "id"        : "P002",
        "name"      : "Op lung Silicon",
        "number"    : 2,
        "price"     : 150_000
    }
]

def print_menu():
    print("=" * 60)
    print("         SHOPPEE CART MANAGEMENT SYSTEM")
    print("=" * 60)
    print("\n  1. Xem chi tiết đơn hàng & Tính tổng tiền")
    print("\n  2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("\n  3. Cập nhật số lượng của một sản phẩm")
    print("\n  4. Xóa sản phẩm khỏi giỏ hàng")
    print("\n  5. Thoát chương trình\n")
    print("=" * 60)

def format_currency(amount):
    return f"{amount:,}".replace(",", ".")

def print_product_and_calculate_price():
    if not cart_items:
        print("\nGiỏ hàng đang trống!\n")
        return

    total_price = 0
    print("\n" + "─" * 72)
    print("                     CHI TIẾT GIỎ HÀNG")
    print("─" * 72)
    print(f"  {'STT':<5} {'Mã SP':<8} {'Tên sản phẩm':<25} {'SL':>4}  {'Đơn giá':>14}  {'Thành tiền':>14}")
    print("─" * 72)

    for i, item in enumerate(cart_items, start=1):
        total_amount = item["number"] * item["price"]
        total_price += total_amount
        print(
            f"  {i:<5} {item['id']:<8} {item['name']:<25} {item['number']:>4}"
            f"  {format_currency(item['price']):>14}  {format_currency(total_amount):>14}"
        )

    print("─" * 72)
    print(f"  Tổng số loại sản phẩm : {len(cart_items)}")
    print(f"  Tổng tiền thanh toán  : {format_currency(total_price)} VND")
    print("─" * 72 + "\n")

def find_item_by_id(item_id):
    for item in cart_items:
        if item["id"] == item_id:
            return item
    return None

def input_products_or_update_quantity():
    id_need_to_find = input("\n  Nhập mã sản phẩm cần tìm: ").strip().upper()
    if not id_need_to_find:
        print("Mã sản phẩm không được để trống!")
        return

    item = find_item_by_id(id_need_to_find)

    if item:
        print(f"Tìm thấy: {item['name']} — Số lượng hiện tại: {item['number']}")
        try:
            quantity = int(input("  Nhập số lượng muốn thêm: "))
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0!")
                return
            item["number"] += quantity
            print(f"Đã cập nhật số lượng: {item['number']}")
        except ValueError:
            print("Vui lòng nhập số hợp lệ!")
    else:
        print(f"  Mã '{id_need_to_find}' chưa tồn tại. Thêm sản phẩm mới:")
        try:
            new_name = input("  Nhập tên sản phẩm    : ").strip()
            if not new_name:
                print("Tên sản phẩm không được để trống!")
                return
            new_quantity = int(input("  Nhập số lượng        : "))
            new_price    = int(input("  Nhập đơn giá (VND)   : "))
            if new_quantity <= 0 or new_price <= 0:
                print("Số lượng và giá phải lớn hơn 0!")
                return

            cart_items.append({
                "id"    : id_need_to_find,
                "name"  : new_name,
                "number": new_quantity,
                "price" : new_price
            })
            print(f"Đã thêm sản phẩm '{new_name}' thành công!")
        except ValueError:
            print("Vui lòng nhập số lượng hoặc giá hợp lệ!")

def update_quantity():
    if not cart_items:
        print("\nGiỏ hàng đang trống!\n")
        return

    id_to_update = input("\n  Nhập mã sản phẩm cần cập nhật: ").strip().upper()
    if not id_to_update:
        print("Mã sản phẩm không được để trống!")
        return

    item = find_item_by_id(id_to_update)

    if not item:
        print(f"Không tìm thấy sản phẩm có mã '{id_to_update}'!")
        return

    print(f"Tìm thấy: {item['name']} — Số lượng hiện tại: {item['number']}")
    try:
        new_quantity = int(input("  Nhập số lượng mới: "))
        if new_quantity <= 0:
            print("Số lượng phải lớn hơn 0!")
            return
        item["number"] = new_quantity
        print(f"Đã cập nhật số lượng của '{item['name']}' thành {new_quantity}!")
    except ValueError:
        print("Vui lòng nhập số hợp lệ!")

def delete_product():
    if not cart_items:
        print("\nGiỏ hàng đang trống!\n")
        return

    id_to_delete = input("\n  Nhập mã sản phẩm cần xóa: ").strip().upper()
    if not id_to_delete:
        print("Mã sản phẩm không được để trống!")
        return

    item = find_item_by_id(id_to_delete)

    if not item:
        print(f"Không tìm thấy sản phẩm có mã '{id_to_delete}'!")
        return

    confirm = input(f"  Bạn có chắc muốn xóa '{item['name']}' không? (y/n): ").strip().lower()
    if confirm == "y":
        cart_items.remove(item)
        print(f"Đã xóa sản phẩm '{item['name']}' khỏi giỏ hàng!")
    else:
        print("  Đã hủy thao tác xóa.")

def run():
    while True:
        print_menu()
        try:
            choice = int(input("  Nhập lựa chọn của bạn: "))

            match choice:
                case 1:
                    print_product_and_calculate_price()
                case 2:
                    input_products_or_update_quantity()
                case 3:
                    update_quantity()
                case 4:
                    delete_product()
                case 5:
                    print("\n  Hẹn gặp lại! 👋\n")
                    break
                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5!")
        except ValueError:
            print(" Vui lòng nhập số hợp lệ!")

if __name__ == "__main__":
    run()