def selection_sort(array):
    for i in range(len(array) - 1):
        k = i
        for j in range( i + 1 , len(array)):
            if array[j] < array[k]:
                k = j
        if k != i:
            array[k], array[i] = array[i] , array[k]

def bubble_sort(array):
    for i in range(len(array) - 1 , 0 , -1):
        for j in range(i):
            if array[j] > array[j + 1]:
                array[j] , array[j + 1] = array[j + 1] , array[j]

def flagged_bubblesort(array):
    for i in range(len(array) -1 , 0 , -1):
        swapped = False
        for j in range(i):
            if array[j] > array[j + 1]:
                array[j] , array[j + 1] = array[j + 1] , array[j]
                swapped = True
        if not swapped:
            break

def insertion_sort(array):
    for i in range(1 , len(array)):
        key = array[i]
        j = i - 1 
        while j >= 0 and key < array[j]:
            array[j + 1] = array[j]
            j = j - 1
        array[j + 1] = key

arraye = [2 , 65 , 2 , 54 , 6 , 2 , 5 , 7 , 0 , 9]

insertion_sort(arraye)
# selection_sort(arraye)
# bubble_sort(arraye)
print(arraye)


# 1. SELECTION_SORT — Chọn phần tử nhỏ nhất rồi đặt về đúng chỗ
# Tư tưởng: Chia mảng thành đoạn đã xếp (bên trái) và đoạn chưa xếp (bên phải). Mỗi lượt chỉ "chốt" đúng 1 giá trị nhỏ nhất của phần còn lại rồi đưa về array[i].
# Hướng code:
# Vòng ngoài for i in range(len(array) - 1) chạy từ trái sang phải để chọn vị trí cần lấp.
# Biến k = i giữ chỉ số nhỏ nhất tạm thời; vòng trong range(i + 1, len(array)) quét hết phần chưa xếp để cập nhật k.
# Kiểm tra if k != i: trước khi đổi chỗ giúp tránh tự swap khi array[i] vốn đã là nhỏ nhất.

# 2. BUBBLE_SORT — Đẩy phần tử lớn nhất "nổi" dần về cuối (bản cơ bản)
# Tư tưởng: So sánh các cặp kề nhau từ trái sang phải; mỗi lượt đưa phần tử lớn nhất của đoạn chưa xếp trôi về biên phải.
# Hướng code:
# Khác với cách đếm xuôi i từ 0, bản này dùng biên phải lùi dần: for i in range(len(array) - 1, 0, -1), trong đó i là chỉ số cuối của cặp kề nhau cần xét ở lượt đó.
# Vòng trong for j in range(i) duyệt j từ 0 đến i - 1, so array[j] với array[j + 1] và đổi chỗ nếu sai thứ tự.
# Đặc trưng: Không có cơ chế dừng sớm nên luôn chạy đủ mọi lượt (kể cả khi mảng đã xếp xong).


# 3. FLAGGED_BUBBLESORT — Bubble sort có cờ phát hiện mảng đã ổn định
# Tư tưởng: Giữ nguyên cơ chế "nổi" phần tử lớn của bubble_sort, nhưng thêm tín hiệu để cắt bỏ các lượt thừa nếu toàn bộ mảng đã đúng thứ tự.
# Hướng code:
# Trước mỗi vòng trong, đặt swapped = False.
# Nếu có ít nhất một lần đổi chỗ, bật swapped = True.
# Sau vòng trong, if not swapped: break thoát ngay vòng ngoài — không cần chạy tiếp các giá trị i nhỏ hơn.


# 4. insertion_sort — Chèn từng phần tử vào đúng khe trong đoạn đã xếp
# Tư tưởng: Coi array[0] đã có thứ tự; lần lượt lấy key = array[i], mở rộng chỗ sang phải cho các phần tử lớn hơn key rồi đặt key vào vị trí trống.
# Hướng code:
# Vòng ngoài for i in range(1, len(array)) duyệt từng phần tử cần chèn.
# Lưu key = array[i] để không mất giá trị khi dịch phải; đặt j = i - 1.
# Vòng while j >= 0 and key < array[j]: vừa chặn biên trái j >= 0, vừa dịch array[j] sang array[j + 1] và lùi j.
# Gán array[j + 1] = key ở cuối lượt để chốt vị trí.