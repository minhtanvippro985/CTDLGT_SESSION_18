"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    message = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"
    if not isinstance(text, str):
        raise ValueError(message)

    seat = text.strip().upper()
    if len(seat) not in (2, 3):
        raise ValueError(message)

    row_text, letter = seat[:-1], seat[-1]
    if not row_text.isascii() or not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError(message)

    row = int(row_text)
    if not (1 <= row <= 40) or str(row) != row_text:
        raise ValueError(message)
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    if isinstance(name, str):
        normalized_name = name.strip().casefold()
        for rank, group in enumerate(GROUPS):
            if normalized_name == group.casefold():
                return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    if isinstance(ticket, str):
        normalized_ticket = ticket.strip().upper()
    else:
        normalized_ticket = ""
    if (len(normalized_ticket) != 6 or not normalized_ticket.startswith("VJ")
            or not normalized_ticket[2:].isascii() or not normalized_ticket[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    normalized_group_rank = group_rank(group)
    normalized_group = GROUPS[normalized_group_rank]
    row, letter = parse_seat(seat)
    normalized_seat = f"{row}{letter}"

    for passenger in passengers:
        existing_ticket = passenger[0].strip().upper()
        if existing_ticket == normalized_ticket:
            raise ValueError(f"Hành khách đã check-in: {normalized_ticket}")

    for passenger in passengers:
        existing_row, existing_letter = parse_seat(passenger[2])
        if (existing_row, existing_letter) == (row, letter):
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    passengers.append([normalized_ticket, normalized_group, normalized_seat])
    return normalized_ticket


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    result = [passenger[:] for passenger in passengers]
    for i in range(1, len(result)):
        key = result[i]
        key_group = group_rank(key[1])
        key_row, key_letter = parse_seat(key[2])
        key_order = key_group, -key_row, key_letter
        j = i - 1
        while j >= 0:
            previous = result[j]
            previous_group = group_rank(previous[1])
            previous_row, previous_letter = parse_seat(previous[2])
            previous_order = previous_group, -previous_row, previous_letter
            if previous_order <= key_order:
                break
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    count = len(passengers)
    number_text = str(k_text).strip()
    if not number_text.isascii() or not number_text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {count}")

    count_to_board = int(number_text)
    if not (1 <= count_to_board <= count):
        raise ValueError(f"Số khách phải từ 1 đến {count}")

    invited = boarding_order(passengers)[:count_to_board]
    invited_tickets = [passenger[0] for passenger in invited]
    invited_ticket_set = set(invited_tickets)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in invited_ticket_set]
    return invited_tickets