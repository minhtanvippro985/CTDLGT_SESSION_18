# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | Không có thêm input | In khách đã xếp; danh sách rỗng: `Không còn khách chờ`. Xếp trên bản sao, không đổi danh sách check-in. |
| 2. Check-in | Mã vé, nhóm, ghế (chuỗi) | In `Đã check-in <mã>` và chuẩn hóa dữ liệu. Sai mã, mã đã có, nhóm sai, ghế sai hoặc ghế đã có người thì in lỗi tương ứng sau `Lỗi: `; không thêm khách. |
| 3. Mời khách | Số khách `k` (chuỗi) | Xóa `k` khách đầu khỏi danh sách chờ; in `Mời lên máy bay: <mã>, ...`. `k` không hợp lệ: `Số khách phải từ 1 đến <n>`. |
| 4. Thoát | Chọn `4` | In số khách chờ và kết thúc. |
| Lựa chọn khác | Chuỗi lựa chọn menu | Báo lựa chọn không hợp lệ rồi hiện lại menu. |

## 2. Luồng chương trình

Khởi tạo 6 khách mẫu → lặp: in menu, đọc lựa chọn và xử lý bằng `match/case`. Mục 1 tạo thứ tự trên bản sao; mục 2 đọc 3 trường, kiểm tra rồi mới thêm; mục 3 kiểm tra `k`, lấy các khách đầu theo thứ tự và xóa khỏi danh sách chờ. Lỗi dữ liệu được in sau `Lỗi: ` rồi quay lại menu; mục 4 in số khách còn lại và dừng.

## 3. Khóa so sánh ba tiêu chí

Khóa là `(hạng nhóm, -số hàng, chữ ghế)`: nhóm theo thứ tự Hỗ trợ đặc biệt, SkyBoss, Thường; dấu âm làm hàng ghế lớn đứng trước; chữ ghế tăng dần A-F. Ví dụ trong nhóm Thường: `31A` trước `31F`, rồi `12C`.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Sao chép danh sách; từ khách thứ hai, lưu `key`, dịch các khách đứng trước có khóa lớn hơn sang phải, rồi chèn `key` vào ô trống. Lưu đồ dạng chữ: `Bắt đầu → i = 1 → còn khách? → lưu key, j = i - 1 → khóa trước > key? → dịch phải, giảm j (lặp) → chèn key → tăng i (lặp) → Kết thúc`.

Chạy tay trên 6 khách mẫu (mã vé sau mỗi lượt chèn):

```text
[VJ1001]
[VJ1002, VJ1001]
[VJ1002, VJ1003, VJ1001]
[VJ1004, VJ1002, VJ1003, VJ1001]
[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001]
[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]
```