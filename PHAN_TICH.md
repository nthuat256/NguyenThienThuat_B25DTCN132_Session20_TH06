# Danh sách chờ nâng hạng Vietnam Airlines – VN220

## 1. Dữ liệu vào và kết quả

Danh sách chờ lưu từng bộ (mã, tên, hạng thẻ, điểm, giờ check-in) theo thứ tự đăng ký. Điểm là số nguyên, các trường khác là chuỗi.

| Chức năng | Nhập từ bàn phím | Kết quả hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem ưu tiên | Không nhập thêm | In danh sách mới theo thứ tự ưu tiên, đánh số từ 1 | Khi trống, in `Lỗi: Danh sách chờ đang trống`. Xem nhiều lần không đổi thứ tự đăng ký. |
| 2. Thêm khách | Năm chuỗi gồm mã, tên, hạng, điểm, giờ | Thêm vào cuối và in mã đã chuẩn hóa, ví dụ `Đã thêm VN1008` | Chấp nhận `vn1008`, `VÀNG` và khoảng trắng thừa trong hạng. Dữ liệu sai không làm thay đổi danh sách. |
| 3. Cấp ghế | Chuỗi biểu diễn số nguyên k | In `Được nâng hạng:`, k người đầu theo ưu tiên và `Còn <n> hành khách chờ` với n là số còn lại | Kiểm tra danh sách trống trước. Nếu có N người, k ngoài 1 đến N hoặc sai định dạng gây lỗi `Lỗi: Số ghế phải từ 1 đến <N>`. Cấp hết thì còn 0 người. |
| 4. Thoát | Không nhập thêm | In `Tạm biệt!` và kết thúc | Không in lại menu. |

Chức năng 2 chỉ báo lỗi đầu tiên theo thứ tự sau.

1. `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`
2. `Lỗi: Hành khách đã trong danh sách chờ: <mã>`
3. `Lỗi: Tên hành khách không được để trống`
4. `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`
5. `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`
6. `Lỗi: Giờ check-in phải có dạng HH:MM` (giờ hợp lệ từ 00:00 đến 23:59).

## 2. Luồng chương trình

1. Gọi `make_waitlist()` một lần khi bắt đầu phiên.
2. In menu và đọc lựa chọn. Nếu sai, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi quay lại bước 2.
3. Với lựa chọn 1–3, đọc các trường cần thiết, gọi hàm nghiệp vụ và in kết quả. Nếu hàm phát sinh `ValueError`, in tiền tố `Lỗi: ` cùng thông báo. Quay về bước 2.
4. Chọn 4 để thoát. Nếu luồng nhập kết thúc, vòng lặp cũng dừng.

## 3. Khóa tuple và chạy tay

`priority_list` gọi `sorted` một lần với khóa `(TIER_RANK[tier], -points, time, code)`. Python so từ trái sang phải và dừng tại cặp giá trị khác nhau đầu tiên. Hạng có số nhỏ hơn được ưu tiên. Trong cùng hạng, điểm cao hơn tạo số âm nhỏ hơn. Nếu điểm bằng nhau, giờ sớm hơn đứng trước vì HH:MM có độ dài cố định. Khi cả ba tiêu chí bằng nhau, mã nhỏ hơn thắng.

| Hành khách theo đăng ký | Hạng | Khóa | Vị trí |
|---|---|---|---:|
| An | Bạc | `(3, -52000, '06:40', 'VN1001')` | 6 |
| Bình | Vàng | `(1, -88000, '06:55', 'VN1002')` | 4 |
| Chi | Bạch kim | `(0, -150000, '07:20', 'VN1003')` | 1 |
| Dũng | Vàng | `(1, -88000, '06:30', 'VN1004')` | 3 |
| Giang | Titan | `(2, -61000, '06:10', 'VN1005')` | 5 |
| Hà | Thường | `(4, 0, '06:05', 'VN1006')` | 7 |
| Khánh | Vàng | `(1, -120000, '07:05', 'VN1007')` | 2 |

Thứ tự cấp ghế là Chi → Khánh → Dũng → Bình → Giang → An → Hà. Nếu cấp 3 ghế, danh sách chờ còn An, Bình, Giang, Hà theo thứ tự đăng ký ban đầu.

Nếu thêm Long (VN1008, Vàng, 88.000 điểm, 06:30) trước khi cấp ghế, Dũng vẫn đứng trước Long vì VN1004 nhỏ hơn VN1008. Cả hai đứng trước Bình vì check-in sớm hơn.

## 4. Hai cách xếp sai

- So trực tiếp tên hạng theo thứ tự Unicode tăng dần cho Bạc → Bạch kim → Thường → Titan → Vàng. An đứng trước Chi, còn Hà đứng trước cả ba khách Vàng.
- Dùng `(TIER_RANK[tier], points, time)` với `reverse=True` cho Hà → An → Giang → Khánh → Bình → Dũng → Chi. Hạng số 4 lên đầu và trong nhóm Vàng cùng 88.000 điểm, Bình lúc 06:55 vượt Dũng lúc 06:30. Khóa này còn thiếu mã nên nếu trùng cả giờ thì thứ tự đăng ký quyết định kết quả.

## 5. Độ phức tạp

Gọi n là số người đang chờ và k là số ghế hợp lệ.

- `TIER_RANK` là bảng băm với năm khóa cố định. Python dùng giá trị băm để tìm ô chứa hạng, nên chi phí tra cứu trung bình là O(1).
- `priority_list` tạo n khóa trong O(n), sắp xếp trong O(n log n) ở trường hợp xấu nhất và dùng O(n) bộ nhớ phụ. Mỗi khóa có bốn thành phần với độ dài giới hạn. Bộ kiểm tra dùng 30.000 khách và giới hạn 2 giây.
- `upgrade` xếp ưu tiên một lần, lấy k người và tạo tập mã trong O(k) trung bình. Duyệt danh sách gốc một lần, tra tập mã để giữ lại người chưa được cấp trong O(n) trung bình. Gán qua lát cắt cập nhật chính danh sách ban đầu. Tổng thời gian trung bình là O(n log n), bộ nhớ phụ O(n).
