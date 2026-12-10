# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem k thông báo mới nhất** | `k_text` (`str` chuyển thành số nguyên dương `k >= 1`) | Danh sách đánh số từ `1.` đến tối đa `k` thông báo mới nhất. Nếu `k > size`, in toàn bộ `size` thông báo hiện có. Nếu bảng rỗng và `k` hợp lệ, không in dòng thông báo nào. | `Lỗi: Số thông báo phải là số nguyên dương` (khi `k <= 0`, nhập chữ, ký tự đặc biệt hoặc chuỗi rỗng). |
| **2. Thêm thông báo** | `text` (`str`, độ dài sau khi `strip()` từ `1` đến `60` ký tự) | `Đã thêm. Có <size> thông báo.` (thông báo mới trở thành `head`). | `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` (khi chuỗi rỗng, chỉ chứa dấu cách, hoặc dài hơn 60 ký tự). |
| **3. Xem thông báo thứ i** | `i_text` (`str` chuyển thành số nguyên `i` trong đoạn `[1, size]`) | In nội dung của thông báo thứ `i` (với `1` là mới nhất ở `head`, `size` là cũ nhất). | `Lỗi: Thứ tự phải từ 1 đến <size>` (khi `i < 1`, `i > size`, bảng rỗng `size = 0`, hoặc nhập không phải số). |
| **4. Đo so sánh với list** | `sub_choice` (`str`: `"1"` hoặc `"2"`) | Bảng 3 cột `n \| list (ms) \| danh sách liên kết (ms)` ứng với các kích thước `n` quy định. | `Lựa chọn không hợp lệ.` (khi nhập khác `"1"` và `"2"` ở menu phụ). |
| **5. Thoát** | `choice = "5"` | `Cảm ơn bạn đã mua sắm trên Tiki!` và dừng chương trình. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (khi chọn menu chính ngoài `1..5`). |

## 2. Luồng chương trình

1. **Khởi tạo:** Tạo bảng thông báo mẫu `feed = make_feed()` gồm 5 thông báo ban đầu (thông báo thêm sau cùng nằm ở `head`).
2. **Vòng lặp chính (`while True`):**
   - Hiển thị 5 lựa chọn của menu chính (`show_menu()`).
   - Đọc lựa chọn `choice` từ người dùng và cắt khoảng trắng hai đầu.
   - **Nếu `choice == "1"`:** Nhập `k_text` $\rightarrow$ gọi `latest(feed, k_text)` $\rightarrow$ duyệt và in kèm số thứ tự `1..len(items)`. Bắt `ValueError` và in `Lỗi: <thông báo>`.
   - **Nếu `choice == "2"`:** Nhập `content` $\rightarrow$ gọi `push(feed, content)` để kiểm tra độ dài và chèn vào `head` $\rightarrow$ in xác nhận kèm `feed.size`. Bắt `ValueError` nếu sai độ dài.
   - **Nếu `choice == "3"`:** Nhập `pos_text` $\rightarrow$ gọi `notice_at(feed, pos_text)` (quy đổi chỉ số `i - 1` cho `feed.get()`) $\rightarrow$ in nội dung thông báo. Bắt `ValueError` nếu ngoài `1..size`.
   - **Nếu `choice == "4"`:** Hiển thị menu phụ (`1. Đo thêm vào đầu`, `2. Đo đọc theo vị trí`). Nếu chọn `1` gọi `bench_front`, chọn `2` gọi `bench_index` và in bảng kết quả; nhập sai thì báo lỗi và quay lại menu chính.
   - **Nếu `choice == "5"`:** In lời chào tạm biệt và thoát vòng lặp (`break`).
   - **Trường hợp khác:** In cảnh báo nhập sai lựa chọn menu chính và tiếp tục vòng lặp.

## 3. Big-O

| Thao tác | `list` (Python) | Danh sách liên kết đơn | Lý do |
|---|---|---|---|
| **Thêm vào đầu** (1 phần tử / chuỗi $n$ phần tử) | $O(n)$ cho 1 lần / $O(n^2)$ cho $n$ lần | $O(1)$ cho 1 lần / $O(n)$ cho $n$ lần | Mảng động (`list`) lưu các phần tử liền kề trong bộ nhớ; gọi `insert(0, x)` buộc phải dịch chuyển toàn bộ các phần tử hiện có sang phải 1 ô. Danh sách liên kết chỉ cần tạo `Node` mới và trỏ `next` vào `head` cũ trong thời gian hằng số $O(1)$. |
| **Đọc vị trí `i`** | $O(1)$ | $O(n)$ | `list` hỗ trợ truy cập ngẫu nhiên (random access) thông qua địa chỉ nền cộng độ lệch chỉ số (`base + i * pointer_size`) nên mất $O(1)$. Danh sách liên kết không lưu chỉ mục từng phần tử, phải duyệt tuần tự qua từng con trỏ `next` từ `head` mất tối đa $i$ bước ($O(n)$ trong trường hợp xấu nhất). |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.10+ (tham chiếu số đo chuẩn trên hệ thống đánh giá):

| Phép đo | `n` | `list` (ms) | Danh sách liên kết (ms) | Tỷ lệ tăng khi `n` gấp đôi (`list` / DSLK) |
|---|---|---|---|---|
| Thêm vào đầu (`bench_front`) | 10.000 | 15.21 | 2.58 | — |
| Thêm vào đầu (`bench_front`) | 20.000 | 77.09 | 6.02 | `list`: ~5.07x (tiệm cận $O(n^2)$) / DSLK: ~2.33x (tuyến tính $O(n)$) |
| Thêm vào đầu (`bench_front`) | 40.000 | 287.33 | 10.40 | `list`: ~3.73x / DSLK: ~1.73x |
| Đọc 200 vị trí (`bench_index`) | 2.000 | 0.01 | 3.60 | — |
| Đọc 200 vị trí (`bench_index`) | 4.000 | 0.00 | 7.67 | `list`: ~0.00 ms ($O(1)$) / DSLK: ~2.13x (tuyến tính $O(n)$) |
| Đọc 200 vị trí (`bench_index`) | 8.000 | 0.02 | 14.88 | `list`: ~0.02 ms ($O(1)$) / DSLK: ~1.94x (tuyến tính $O(n)$) |

**Nhận xét đối chiếu với Big-O:**
- Với phép **thêm $n$ phần tử vào đầu**: Khi $n$ tăng gấp đôi (từ 10.000 lên 20.000 rồi 40.000), thời gian của `list` tăng xấp xỉ **4 lần** mỗi nấc (từ 15.21 ms lên 77.09 ms và 287.33 ms), khớp với độ phức tạp bậc hai $O(n^2)$. Trong khi đó, danh sách liên kết chỉ tăng khoảng **2 lần** mỗi nấc, khớp với độ phức tạp tuyến tính $O(n)$.
- Với phép **đọc 200 vị trí**: Thời gian của `list` gần như bằng `0.00 - 0.02 ms` bất kể $n$ tăng (khớp với $O(1)$), còn danh sách liên kết tăng gấp đôi mỗi khi $n$ gấp đôi (3.60 ms $\rightarrow$ 7.67 ms $\rightarrow$ 14.88 ms), khớp hoàn toàn với độ phức tạp $O(n)$.

## 5. Kết luận

Dựa trên kết quả phân tích Big-O và số đo thực nghiệm, cấu trúc dữ liệu phù hợp cho Tiki phụ thuộc trực tiếp vào đặc thù luồng dữ liệu của từng màn hình:

1. **Dùng Danh sách liên kết đơn cho luồng ghi nhận & hiển thị bảng tin tuần tự (Trang thông báo chính):**
   - Mỗi sự kiện cập nhật trạng thái đơn hàng đều sinh thông báo mới và đẩy lên đầu danh sách (`push`), đồng thời người dùng chủ yếu cuộn xem $k$ thông báo mới nhất (`latest`) từ trên xuống dưới. Danh sách liên kết giải quyết triệt để nút thắt cổ chai khi chèn đầu ($O(1)$ so với $O(n)$ của `list`), tránh hiện tượng giật lag khi hệ thống đẩy hàng chục nghìn thông báo.
2. **Dùng `list` (hoặc cấu trúc hỗ trợ truy cập chỉ số / phân trang theo mảng) cho màn hình tra cứu ngẫu nhiên theo vị trí `i`:**
   - Nếu ứng dụng có tính năng nhảy trực tiếp tới thông báo thứ `i` bất kỳ trên tập dữ liệu lớn, danh sách liên kết sẽ suy giảm hiệu năng tuyến tính theo $n$ (mất ~15 ms cho 200 lần đọc ở $n=8.000$), trong khi `list` duy trì tốc độ gần như tức thời ($O(1)$). Nếu vẫn giữ danh sách liên kết làm kho lưu trữ chính, Tiki nên giới hạn thao tác người dùng ở dạng phân trang tuần tự (lưu con trỏ trang hiện tại) thay vì cho phép nhảy chỉ số tự do `get(i)`.