# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm | Chọn thuật toán 1-3 | Danh sách theo giá tăng dần, cùng giá theo mã; in số phép so sánh | Menu phụ sai: lựa chọn không hợp lệ; danh sách gốc không đổi |
| 2. Thêm sản phẩm | Mã, tên, giá (chuỗi) | In Đã thêm <mã>; chuẩn hóa mã viết hoa | Mã sai/trùng, tên trống, hoặc giá không nguyên/ngoài 10-100000: in Lỗi: ...; dữ liệu không đổi |
| 3. Đo thời gian | Không có thêm input | Bảng thời gian cho n=500, 1000, 2000; cùng dữ liệu cho ba thuật toán | Dữ liệu được tạo trước khi bấm giờ |
| 4. Thoát | Chọn 4 | In lời chào và kết thúc | Lựa chọn menu sai sẽ được báo và hiện lại menu |

## 2. Luồng chương trình (cả menu phụ)

Khởi tạo sản phẩm mẫu → lặp menu chính match/case. Mục 1 mở menu thuật toán, xếp bản sao, in danh sách và bộ đếm. Mục 2 kiểm tra đủ mã, tên, giá rồi mới thêm. Mục 3 đo ba thuật toán trên dữ liệu ngẫu nhiên dựng sẵn. Lỗi dữ liệu in sau Lỗi:  và quay lại menu; mục 4 kết thúc.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Khóa so sánh là (giá, mã), nên hai sản phẩm giá 690 có DMX101 trước DMX102.

| Thuật toán | So sánh trên mẫu | Tổng |
|---|---:|---:|
| Selection | 4 + 3 + 2 + 1 | 10 |
| Bubble (dừng sớm) | 4 + 3 + 2 | 9 |
| Insertion | 1 + 2 + 3 + 1 | 7 |

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 41.8 | 41.2 | 14.1 |
| 1000 | 159.6 | 203.9 | 68.8 |
| 2000 | 924.3 | 1306.7 | 340.5 |

Phiên bản Python, máy đo: Python 3.14.5 trên Windows. Bảng lấy trung vị của 3 lượt benchmark; mỗi lượt lấy trung vị 3 lần đo.

## 5. Nhận xét

Khi n gấp đôi, thời gian đo được tăng lần lượt khoảng 3.82x / 4.94x / 4.89x (500→1000), rồi 5.79x / 6.41x / 4.95x (1000→2000). Thời gian vẫn chịu ảnh hưởng môi trường chạy; số phép so sánh ổn định và không phụ thuộc máy nên đáng tin hơn để so sánh thuật toán. Với dữ liệu ngẫu nhiên, các thuật toán có hành vi bậc O(n²); Bubble có thể dừng sớm, còn dữ liệu đã xếp giúp Bubble và Insertion chỉ cần n-1 phép so sánh.