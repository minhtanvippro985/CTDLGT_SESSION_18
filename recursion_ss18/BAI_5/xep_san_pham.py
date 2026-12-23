"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    if isinstance(code, str):
        normalized_code = code.strip().upper()
    else:
        normalized_code = ""
    if (len(normalized_code) != 6 or not normalized_code.startswith("DMX")
            or not normalized_code[3:].isascii() or not normalized_code[3:].isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    for product in products:
        if product[0].strip().upper() == normalized_code:
            raise ValueError(f"Mã đã có: {normalized_code}")

    normalized_name = name.strip() if isinstance(name, str) else ""
    if not normalized_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_digits = str(price_text).strip()
    if not price_digits.isascii() or not price_digits.isdigit():
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price_value = int(price_digits)
    if not 10 <= price_value <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([normalized_code, normalized_name, price_value])
    return normalized_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = [product[:] for product in products]
    comparisons = 0

    if algorithm == "selection":
        for i in range(len(result) - 1):
            min_index = i
            for j in range(i + 1, len(result)):
                comparisons += 1
                if (result[j][2], result[j][0]) < (result[min_index][2], result[min_index][0]):
                    min_index = j
            result[i], result[min_index] = result[min_index], result[i]
    elif algorithm == "bubble":
        for end in range(len(result) - 1, 0, -1):
            swapped = False
            for i in range(end):
                comparisons += 1
                if (result[i][2], result[i][0]) > (result[i + 1][2], result[i + 1][0]):
                    result[i], result[i + 1] = result[i + 1], result[i]
                    swapped = True
            if not swapped:
                break
    else:
        for i in range(1, len(result)):
            key = result[i]
            key_order = key[2], key[0]
            j = i - 1
            while j >= 0:
                comparisons += 1
                previous_order = result[j][2], result[j][0]
                if previous_order <= key_order:
                    break
                result[j + 1] = result[j]
                j -= 1
            result[j + 1] = key

    return result, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion), lấy trung vị 3 lần đo."""
    generator = random.Random(5)
    measurements = []

    for size in sizes:
        products = [
            [f"DMX{index % 1000:03d}", f"Sản phẩm {index}", generator.randint(10, 100000)]
            for index in range(size)
        ]
        timings = []
        for algorithm in ALGORITHMS:
            samples = timeit.repeat(
                lambda: sort_products(products, algorithm), repeat=3, number=1
            )
            elapsed_ms = (sum(samples) - min(samples) - max(samples)) * 1000
            timings.append(elapsed_ms)
        measurements.append((size, *timings))

    return measurements