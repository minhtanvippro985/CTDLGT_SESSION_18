# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô | Không có thêm input | In các lô theo hạn tăng dần; cùng hạn theo mã | Kho rỗng thì không có dòng lô |
| 2. Nhập lô | Mã, tên thuốc, hạn dùng (chuỗi) | In Đã nhập lô <mã>; mã được chuẩn hóa viết hoa | In Lỗi: Mã lô không được để trống, Lỗi: Mã lô đã có: <mã>, Lỗi: Tên thuốc không được để trống hoặc Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ; kho không đổi khi lỗi |
| 3. Xuất lô | Không có thêm input | Lấy lô hạn sớm nhất (cùng hạn lấy mã nhỏ hơn), rồi in thông tin lô | Kho rỗng: Lỗi: Kho trống |
| 4. Lô hết hạn | Ngày kiểm tra YYYY-MM-DD (chuỗi) | In các lô có hạn trước ngày kiểm tra, theo hạn tăng dần | Ngày sai: Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ; không có lô phù hợp: Không có lô hết hạn; lô đúng ngày kiểm tra chưa hết hạn |
| 5. Thoát | Chọn 5 | In số lô còn lại và kết thúc | — |
| Lựa chọn khác | Chuỗi lựa chọn menu | In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi hiện lại menu | — |

## 2. Luồng chương trình

Khởi tạo kho mẫu → lặp: in menu và đọc lựa chọn → match/case xử lý một chức năng → bắt lỗi ValueError và in Lỗi: ... nếu có → quay lại menu. Chọn 5 thì in số lô còn lại và dừng.

## 3. So sánh ngày dạng chuỗi

Với định dạng YYYY-MM-DD cố định độ dài, thứ tự từ trái sang phải là năm, tháng, ngày nên thứ tự từ điển cũng là thứ tự thời gian. Ví dụ 2026-03-15 < 2026-12-01 đúng cả khi so chuỗi lẫn so ngày. Với DD/MM/YYYY, 01/12/2026 đứng trước 15/03/2026 khi so chuỗi do ngày 01 < 15, nhưng ngày 1 tháng 12 thực tế đến sau ngày 15 tháng 3.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

Sắp xếp bản sao của danh sách theo khóa (hạn dùng, mã lô). Với mỗi phần tử từ vị trí thứ hai: lưu làm key, dịch các phần tử lớn hơn khóa một vị trí sang phải, rồi chèn key vào ô trống.

Minh họa các lượt chèn mã lô mẫu:

text
[L01]
[L02, L01]
[L02, L03, L01]
[L04, L02, L03, L01]


Lưu đồ dạng chữ: Bắt đầu → i = 1 → còn phần tử? → lưu key, j = i - 1 → phần tử trước lớn hơn key? → dịch phải và giảm j (lặp) → chèn key → tăng i (lặp) → Kết thúc.

Đếm một phép so sánh mỗi lần kiểm tra khóa (hạn dùng, mã lô) trong vòng lặp:

| Trường hợp | Số phép so sánh |
|---|---:|
| Danh sách đã xếp, n lô | n - 1 |
| 3.000 lô đã xếp và thêm lô lệch gần đầu (Bẫy 5) | 2.999 + 3.000 = 5.999 |
| Danh sách xếp ngược, n lô | n(n - 1) / 2 |

Trường hợp đã xếp chỉ cần một lần kiểm tra thất bại cho mỗi phần tử. Với danh sách gần xếp, các phần tử cũ chỉ cần một lần kiểm tra; phần tử thêm vào đi qua các phần tử lớn hơn nó. Danh sách xếp ngược phải kiểm tra và dịch tất cả phần tử đứng trước mỗi khóa.
