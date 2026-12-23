"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def show_products(products):
    """In sản phẩm theo giá và mã đã sắp xếp."""
    for code, name, price in products:
        print(f"{code} | {name} | {price} nghìn")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                print("1. Selection sort")
                print("2. Bubble sort")
                print("3. Insertion sort")
                algorithm_choice = input("Chọn thuật toán (1-3): ").strip()
                match algorithm_choice:
                    case "1":
                        algorithm = ALGORITHMS[0]
                    case "2":
                        algorithm = ALGORITHMS[1]
                    case "3":
                        algorithm = ALGORITHMS[2]
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                        continue

                sorted_products, comparisons = sort_products(products, algorithm)
                show_products(sorted_products)
                print(f"Số phép so sánh: {comparisons}")
            case "2":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
                try:
                    added_code = add_product(products, code, name, price_text)
                    print(f"Đã thêm {added_code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                results = bench([500, 1000, 2000])
                print("n | selection (ms) | bubble (ms) | insertion (ms)")
                for size, selection_ms, bubble_ms, insertion_ms in results:
                    print(
                        f"{size} | {selection_ms:.1f} | "
                        f"{bubble_ms:.1f} | {insertion_ms:.1f}"
                    )
            case "4":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()