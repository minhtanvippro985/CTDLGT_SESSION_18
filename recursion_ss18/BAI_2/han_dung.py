"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    if not isinstance(text, str):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    cleaned = text.strip()
    parts = cleaned.split("-")
    if len(parts) != 3:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year_str, month_str, day_str = parts
    if not (len(year_str) == 4 and len(month_str) == 2 and len(day_str) == 2):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    if not (year_str.isdigit() and month_str.isdigit() and day_str.isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year = int(year_str)
    month = int(month_str)
    day = int(day_str)

    if not (2020 <= year <= 2040) or not (1 <= month <= 12):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    max_day = 29 if (month == 2 and is_leap) else days_in_month[month - 1]

    if not (1 <= day <= max_day):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    return cleaned


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    normalized_code = code.strip().upper()
    if not normalized_code:
        raise ValueError("Mã lô không được để trống")

    normalized_drug = drug.strip()
    if not normalized_drug:
        raise ValueError("Tên thuốc không được để trống")

    normalized_date = date_text.strip()
    if not check_date(normalized_date):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    for existing_lot in lots:
        if existing_lot[0].strip().upper() == normalized_code:
            raise ValueError(f"Mã lô đã có: {normalized_code}")

    lots.append([normalized_code, normalized_drug, normalized_date])
    return normalized_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = [lot[:] for lot in lots]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and (key[2] < result[j][2] or (key[2] == result[j][2] and key[0] < result[j][0])):
            result[j + 1] = result[j]
            j = j - 1
        result[j + 1] = key
    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    
    best_index = 0
    best_key = (lots[0][2], lots[0][0])

    for i in range(1, len(lots)):
        candidate_key = (lots[i][2], lots[i][0])
        if candidate_key < best_key:
            best_key = candidate_key
            best_index = i

    return lots.pop(best_index)

def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    normalized_today = today_text.strip()
    if not check_date(normalized_today):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    expired_lots = [lot[:] for lot in lots if lot[2] < normalized_today]
    return sort_by_expiry(expired_lots)