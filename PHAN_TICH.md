# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | Lựa chọn menu `1` (`str`) | Chuỗi dạng `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` (hoặc thông báo lộ trình rỗng) | Nhập menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 2. Chèn điểm dừng (`insert_stop`) | Vị trí `pos` (`str` -> số nguyên `1` đến `n + 1`) và tên điểm dừng (`str` không rỗng) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | - Vị trí không phải số nguyên hoặc ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>`<br>- Tên điểm dừng rỗng/chỉ có khoảng trắng: `Lỗi: Tên điểm dừng không được để trống.` |
| 3. Xóa điểm dừng (`remove_stop`) | Vị trí `pos` (`str` -> số nguyên `1` đến `n`) | `Đã xóa <tên> (dịch <k> điểm).` | - Lộ trình rỗng: `Lỗi: Lộ trình đang trống, không thể xóa.`<br>- Vị trí không phải số nguyên hoặc ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 4.1. Đảo ngược lộ trình (`reverse_route`) | Chọn `4` -> `1` (`str`) | In số lần đổi chỗ (ví dụ `Đã đảo ngược lộ trình (đổi chỗ <số> lần).`) | - Lộ trình rỗng hoặc 1 điểm: đổi chỗ `0` lần, không lỗi.<br>- Menu phụ sai: `Lựa chọn sắp xếp không hợp lệ.` |
| 4.2. Bắt đầu từ điểm thứ k (`rotate_route`) | Chọn `4` -> `2` (`str`), sau đó nhập `k` (`str` -> số nguyên `1` đến `n`) | In số lần đổi chỗ (ví dụ `Đã xoay lộ trình bắt đầu từ điểm 3 (đổi chỗ <số> lần).`) | - `k` không phải số nguyên hoặc ngoài `1..n`: `Lỗi: Điểm bắt đầu phải từ 1 đến <n>`<br>- Lộ trình rỗng: `Lỗi: Lộ trình đang trống.` |
| 5. Thoát | Chọn `5` (`str`) | Dừng vòng lặp menu và thoát chương trình | Nhập menu sai (khác `1`–`5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `route = make_route()` (5 điểm dừng mẫu).
2. Lặp lại cho đến khi chọn `5`:
   - In tiêu đề `===== AHAMOVE - LỘ TRÌNH HÔM NAY =====` và menu `1` đến `5`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: in lộ trình đánh số từ `1`, nối bằng `" -> "`.
   - Nếu `choice == "2"`:
     - Đọc `raw_pos = input("Vị trí chèn: ").strip()` và `name = input("Tên điểm dừng: ")`.
     - Kiểm tra `raw_pos` có là số nguyên trong `1 .. len(route) + 1` và `check_name(name)` hợp lệ.
     - Gọi `insert_stop(route, pos, name.strip())`, in `Đã chèn vào vị trí {pos} (dịch {shifted} điểm).` (hoặc thông báo lỗi tương ứng).
   - Nếu `choice == "3"`:
     - Nếu `len(route) == 0`: in `Lỗi: Lộ trình đang trống, không thể xóa.`.
     - Ngược lại đọc `raw_pos = input("Vị trí xóa: ").strip()`, kiểm tra số nguyên trong `1 .. len(route)`, gọi `remove_stop(route, pos)`, in `Đã xóa {removed_name} (dịch {shifted} điểm).` (hoặc thông báo lỗi).
   - Nếu `choice == "4"`:
     - In menu phụ `1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k`, đọc `sub = input("Chọn thao tác: ").strip()`.
     - Nếu `sub == "1"`: gọi `swaps = reverse_route(route)` và in kết quả + số lần đổi chỗ.
     - Nếu `sub == "2"`: đọc `raw_k = input("Bắt đầu từ điểm thứ k: ").strip()`, kiểm tra số nguyên `1 .. len(route)`, gọi `swaps = rotate_route(route, k)` và in kết quả + số lần đổi chỗ.
     - Ngược lại: in `Lựa chọn sắp xếp không hợp lệ.`.
   - Nếu `choice == "5"`: `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | `n` điểm (dịch lùi từ cuối về chỉ số `0`) | `n - idx` điểm (dịch lùi từ cuối về chỉ số chèn) | `0` điểm (thêm vào cuối) | Thời gian: $O(n)$<br>Không gian phụ: $O(1)$ |
| Xóa | `n - 1` điểm (dịch tới từ chỉ số `1` đến `n - 1`) | `n - 1 - idx` điểm (dịch tới từ `idx + 1` đến `n - 1`) | `0` điểm (bỏ phần tử cuối) | Thời gian: $O(n)$<br>Không gian phụ: $O(1)$ |

## 4. Xoay bằng ba lần đảo

Giả sử lộ trình ban đầu gồm 5 điểm (chỉ số `0..4`, bắt đầu từ điểm thứ `k = 3`, tức chỉ số `cut = k - 1 = 2`):
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn sau | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` |
| Đảo cả list | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` |

**Vì sao ba lần đảo cho đúng kết quả?**
Đặt lộ trình ban đầu là $AB$ (với $A$ là đoạn trước điểm thứ $k$, dài $m = k - 1$, và $B$ là đoạn từ điểm thứ $k$ đến cuối, dài $n - m$). Đảo $A$ thành $A^R$, đảo $B$ thành $B^R$, rồi đảo toàn bộ $(A^R B^R)^R$ sẽ thu được $(B^R)^R (A^R)^R = BA$, tức đoạn $B$ đưa lên đầu và đoạn $A$ dời xuống cuối giữ nguyên thứ tự nội bộ.

Số lần đổi chỗ, bộ nhớ phụ:
- **Số lần đổi chỗ:** Tổng cộng $\lfloor m / 2 \rfloor + \lfloor (n - m) / 2 \rfloor + \lfloor n / 2 \rfloor \approx n$ lần đổi chỗ (với $n = 5, k = 3$: $1 + 1 + 2 = 4$ lần). Thời gian là $O(n)$.
- **Bộ nhớ phụ:** $O(1)$ (chỉ dùng vài biến chỉ số và biến tạm khi đổi chỗ, không cắt lát hay tạo list mới; khác với cách cắt lát `route[k-1:] + route[:k-1]` tốn thêm $O(n)$ bộ nhớ).