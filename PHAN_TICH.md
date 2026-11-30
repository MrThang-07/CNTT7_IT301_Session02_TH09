# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp lỗi / biên |
|---|---|---|---|
| 1. Ghi đơn mới | Số thứ tự món (chuỗi, 1-5), số ly (chuỗi, 1-20) | Thêm `[mã đơn, tên món, số ly]` vào cuối sổ; mã tăng theo số đơn, ví dụ `TCH0007` | Món sai: `Món phải là số từ 1 đến 5`; số ly sai: `Số ly phải là số nguyên từ 1 đến 20`. Sổ không đổi nếu dữ liệu không hợp lệ |
| 2. Báo cáo cuối ca | Sổ đơn; `top = 3` | In tổng số ly, số món khác nhau, món bán nhiều nhất và tối đa 3 mã đơn gần nhất (mới nhất trước) | Sổ rỗng: `Ca này chưa có đơn nào.`; nếu hòa số ly, lấy món xuất hiện trước |
| 3. Tra cứu đơn | Mã đơn (chuỗi) | In mã, số ly và tên món nếu tìm thấy | Không có mã phù hợp: `Không tìm thấy đơn.`; không phân biệt hoa/thường |
| 4. Đo hiệu năng | Không nhập; dùng các cỡ sổ 5.000, 10.000, 20.000 | In thời gian chạy `report_slow` và `report_fast` theo mili giây | Thời gian phụ thuộc máy và tải hệ thống |
| 5. Thoát | Lựa chọn `5` | In `Đã chốt ca. Hẹn gặp lại!` và kết thúc | Lựa chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

**Luồng chương trình:** tạo sổ mẫu → hiển thị menu trong vòng lặp → đọc lựa chọn → gọi chức năng tương ứng → quay lại menu; chỉ kết thúc khi chọn 5. Với ghi đơn, kiểm tra món trước, sau đó kiểm tra số ly; chỉ thêm vào sổ sau khi cả hai hợp lệ.

## 2. Các đoạn của `report_slow`

Ký hiệu `n` là số đơn, `d` là số món khác nhau.

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| Tạo `drinks` | Lấy danh sách món không trùng theo thứ tự xuất hiện | `in` kiểm tra list; `drinks + [..]` tạo list mới | Có tối đa `n` lần kiểm tra, mỗi lần có thể quét tối đa `d`; phép nối sao chép tối đa `d` phần tử | O(n·d) |
| Tính món bán chạy | Với mỗi món, quét toàn bộ đơn để cộng số ly | Duyệt list đơn lặp lại `d` lần | `d·n` lượt kiểm tra/cộng | O(n·d) |
| Tính tổng số ly | Duyệt sổ và cộng số ly | Duyệt list một lần | `n` | O(n) |
| Lấy đơn gần nhất | Duyệt sổ, chèn mã vào đầu rồi cắt bớt | `insert(0, ...)` dịch phần tử; `pop()` cuối list | `n` lần chèn, mỗi lần có thể dịch số phần tử tăng dần | O(n²) |

Đoạn chèn đầu bằng `insert(0, ...)` là điểm làm bản cũ chậm nhất khi `n` lớn vì mỗi lần chèn phải dịch các phần tử đã có. Phần tính tổng món cũng tốn O(n·d), nhưng với dữ liệu có số món ít hơn nhiều so với số đơn thì thao tác chèn đầu vẫn là nút thắt rõ rệt.

## 3. Thiết kế `report_fast`

- Duyệt sổ đúng một lần, cộng tổng số ly ngay trong lượt duyệt.
- Dùng hai list song song: `drinks` lưu tên món theo thứ tự xuất hiện đầu tiên; `cup_counts` lưu tổng số ly tương ứng. Khi gặp món đã có, tìm vị trí bằng `index` rồi cộng dồn; nếu chưa có thì thêm vào cuối hai list.
- Duyệt các tổng số ly để tìm món lớn nhất. Chỉ cập nhật khi gặp số lớn hơn, vì vậy khi hòa sẽ giữ món xuất hiện trước.
- Lấy `orders[-top:]` rồi duyệt ngược bằng `reversed`; trường hợp `top <= 0` trả list rỗng. Không sửa sổ đầu vào.

Thiết kế không dùng `dict` hoặc `set`, không chèn/xóa ở đầu list và không nối list bằng `+` trong vòng lặp. Với `d` món khác nhau, thời gian là O(n·d + d + top), bộ nhớ phụ O(d + top). Trong bộ dữ liệu giả lập có 30 món, `d` bị chặn ở 30 nên thời gian thực tế tăng gần tuyến tính theo `n`. Nếu số món khác nhau có thể tăng cùng `n`, độ phức tạp tổng quát vẫn là O(n·d + top).

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| `report_slow` | O(n² + n·d), do chèn đầu list O(n²) | O(n + d) |
| `report_fast` | O(n·d + d + top) | O(d + top) |

Phiên bản Python: **3.13.5**. Môi trường đo: **Linux x86_64**. Số đo thay đổi theo CPU, phiên bản Python và tải hệ thống; đây là số đo trên môi trường thực hiện bài.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---:|---:|
| 5.000 | 6.89 | 1.82 |
| 10.000 | 18.12 | 3.58 |
| 20.000 | 56.35 | 7.46 |

## Nghiên cứu mở rộng

### Cách đo thời gian đáng tin

`time.perf_counter()` là đồng hồ có độ phân giải cao, đơn điệu, phù hợp để đo khoảng thời gian đã trôi qua. Lấy mốc trước và sau khi gọi hàm rồi trừ hai giá trị. Đo 20 lần giúp quan sát độ dao động; giá trị nhỏ nhất thường gần với thời gian khi ít bị tiến trình khác làm gián đoạn, còn trung vị ít bị một vài lần đo bất thường kéo lệch.

`timeit.repeat()` tự thực hiện nhiều lần đo độc lập và giảm ảnh hưởng của chi phí thiết lập đo. Với `repeat=5, number=10`, chương trình có 5 kết quả; mỗi kết quả là thời gian chạy 10 lần gọi. Chia mỗi kết quả cho 10 để có thời gian trung bình mỗi lần gọi. Báo cáo nhỏ nhất, lớn nhất và trung vị để thấy cả mức tốt nhất lẫn độ dao động.

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---:|---:|---:|
| 20 lần `perf_counter` | 16.7559 ms | 19.8321 ms | 17.2787 ms |
| `timeit.repeat` (5 nhóm, 10 lần/nhóm; tính ms/lần gọi) | 16.7411 ms | 17.3154 ms | 17.2099 ms |

**Vì sao các lần đo chênh nhau?** Hệ điều hành có thể chuyển CPU sang tiến trình khác; CPU thay đổi xung nhịp; bộ nhớ đệm, quản lý bộ nhớ và tác vụ nền ảnh hưởng thời gian. Các lần đo `perf_counter` chỉ gọi một lần nên dễ dao động hơn. `timeit.repeat` lấy trung bình của 10 lần trong mỗi nhóm nên thường ổn định hơn, nhưng vẫn chịu ảnh hưởng của tải máy.

**Cách chạy:** `python nghien_cuu.py`. Chương trình tạo sổ 50.000 đơn, đo 20 lần riêng lẻ bằng `perf_counter`, sau đó đo bằng `timeit.repeat(repeat=5, number=10)`.

**Nguồn đã đọc:**
1. Python documentation — `time.perf_counter`: https://docs.python.org/3/library/time.html#time.perf_counter
2. Python documentation — `timeit.repeat`: https://docs.python.org/3/library/timeit.html#timeit.repeat
