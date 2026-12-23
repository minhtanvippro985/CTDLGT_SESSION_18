"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def show_passengers(passengers):
    """In danh sách khách theo đúng thứ tự mời lên máy bay."""
    for index, (ticket, group, seat) in enumerate(passengers, start=1):
        print(f"{index}. {ticket} | {group} | ghế {seat}")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                ordered = boarding_order(passengers)
                if ordered:
                    show_passengers(ordered)
                else:
                    print("Không còn khách chờ")
            case "2":
                ticket = input("Mã vé: ")
                group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
                seat = input("Ghế: ")
                try:
                    checked_in_ticket = check_in(passengers, ticket, group, seat)
                    print(f"Đã check-in {checked_in_ticket}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                k_text = input("Số khách cần mời: ")
                try:
                    invited_tickets = board(passengers, k_text)
                    print("Mời lên máy bay: " + ", ".join(invited_tickets))
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()