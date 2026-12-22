# Đề xuất và phân tích giải pháp: đối soát giỏ hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `same_items_v1(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` (danh sách mã SKU trên ứng dụng và web) | `bool`: `True` nếu hai giỏ có đúng các mã món với đúng số lần xuất hiện; `False` nếu lệch | - **Bẫy 1 (khác thứ tự):** `True`.<br>- **Bẫy 2 (cùng mã, khác số lần):** `False`.<br>- **Bẫy 3 (giỏ rỗng / khác độ dài):** `([], [])` → `True`; khác độ dài → `False` ngay ở bước kiểm tra đầu.<br>- **Bẫy 4 (không sửa giỏ gốc):** làm việc trên bản sao `cart_a[:]`, `cart_b[:]`, giỏ gốc giữ nguyên.<br>- **Bẫy 5 (giỏ sỉ 3.000 món gần xếp):** vẫn trả về `True` nhưng chạy chậm vì luôn $O(n^2)$. |
| `same_items_v2(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` | `bool`: `True` nếu hai giỏ khớp hoàn toàn (cả số lần); `False` nếu lệch | Giống `same_items_v1` ở Bẫy 1–4; ở **Bẫy 5 (3.000 món gần xếp)** đạt tốc độ gần tuyến tính $O(n)$ nhờ tính thích ứng của Insertion sort. |
| `compare_carts(cart_a, cart_b)` | `cart_a`, `cart_b`: `list[str]` | `str`: `"Khớp <n> món"` nếu hai giỏ khớp; `"Lệch món: cần đồng bộ lại"` nếu cùng số món nhưng khác nội dung | - **Bẫy 1:** `"Khớp 2 món"`.<br>- **Bẫy 2:** `"Lệch món: cần đồng bộ lại"`.<br>- **Bẫy 3:** hai giỏ rỗng → `"Khớp 0 món"`; khác độ dài → `"Lệch số món: ứng dụng <len_a>, web <len_b>"`.<br>- **Bẫy 4:** không thay đổi `cart_a`, `cart_b`.<br>- **Bẫy 5:** gọi 20 lần trên 3.000 món gần xếp xong trong ~`0.021s` (< `1s`), trả về `"Khớp 3000 món"`. |

## 2. Giải pháp 1: Selection sort trên bản sao (`same_items_v1`)

### Ý tưởng
Kiểm tra nhanh độ dài hai giỏ; nếu bằng nhau thì tạo hai bản sao `copy_a`, `copy_b` để không ảnh hưởng dữ liệu gốc. Sắp xếp tăng dần cả hai bản sao bằng **Selection sort** (ở mỗi bước chọn phần tử nhỏ nhất trong phần chưa sắp xếp đưa về đầu), sau đó duyệt so sánh từng cặp phần tử ở cùng chỉ số `copy_a[i] == copy_b[i]`.

### Minh họa trên ví dụ kịch bản
- Giỏ ứng dụng: `app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]`
- Giỏ web: `web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]`
- Sau Selection sort trên hai bản sao:
  - `copy_a = ["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`
  - `copy_b = ["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`
- So sánh từng vị trí `0..4` đều khớp → trả về `True`; `app` và `web` giữ nguyên.

### Giải thuật từng bước
- **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
- **B2:** Tạo bản sao `copy_a = cart_a[:]` và `copy_b = cart_b[:]`.
- **B3:** Sắp xếp `copy_a` bằng Selection sort: với `i` từ `0` đến `n - 2`, tìm chỉ số `min_idx` của phần tử nhỏ nhất trong đoạn `[i..n-1]`, nếu `min_idx != i` thì đổi chỗ `copy_a[i]` và `copy_a[min_idx]`.
- **B4:** Sắp xếp `copy_b` bằng Selection sort tương tự B3.
- **B5:** Duyệt `idx` từ `0` đến `n - 1`: nếu `copy_a[idx] != copy_b[idx]` thì trả về `False`.
- **B6:** Hết vòng lặp không phát hiện lệch → trả về `True`.

### Lưu đồ giải pháp 1
```mermaid
flowchart TD
    A["Bắt đầu same_items_v1(cart_a, cart_b)"] --> B{"len(cart_a) == len(cart_b)?"}
    B -- "Không" --> C["Trả về False"]
    B -- "Có" --> D["Tạo copy_a = cart_a[:], copy_b = cart_b[:]"]
    D --> E["Selection sort trên copy_a và copy_b"]
    E --> F["Duyệt idx = 0..n-1: copy_a[idx] == copy_b[idx]?"]
    F -- "Có cặp khác nhau" --> C
    F -- "Tất cả đều khớp" --> G["Trả về True"]
```

## 3. Giải pháp 2: Insertion sort trên bản sao (`same_items_v2`)

### Ý tưởng
Giữ nguyên khung kiểm tra độ dài và sao chép bản sao `copy_a`, `copy_b`, nhưng thay thuật toán sắp xếp bằng **Insertion sort**. Ở mỗi bước `i`, chèn phần tử `items[i]` vào đúng vị trí trong đoạn đầu `[0..i-1]` đã sắp xếp bằng cách dịch các phần tử lớn hơn sang phải; sau đó đối chiếu từng cặp `copy_a[idx] == copy_b[idx]`. Nhờ tính chất thích ứng, khi giỏ đã gần xếp theo mã, vòng `while` dừng gần như ngay lập tức nên toàn bộ quá trình chỉ tốn khoảng $O(n)$.

### Minh họa trên ví dụ kịch bản
- Giỏ ứng dụng: `app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]`
  - `i=1` (`SKU101`): chèn trước `SKU203` → `["SKU101", "SKU203", ...]`
  - `i=2` (`SKU101`): chèn trước `SKU203` → `["SKU101", "SKU101", "SKU203", ...]`
  - `i=3` (`SKU450`): đứng yên → `["SKU101", "SKU101", "SKU203", "SKU450", ...]`
  - `i=4` (`SKU377`): chèn trước `SKU450` → `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]`
- Thực hiện tương tự cho `copy_b` cũng cho `["SKU101", "SKU101", "SKU203", "SKU377", "SKU450"]` → so sánh khớp 5/5 → trả về `True`.

### Giải thuật từng bước
- **B1:** Nếu `len(cart_a) != len(cart_b)`, trả về `False`.
- **B2:** Tạo bản sao `copy_a = cart_a[:]` và `copy_b = cart_b[:]`.
- **B3:** Sắp xếp `copy_a` bằng Insertion sort: với `i` từ `1` đến `n - 1`, giữ `current_item = copy_a[i]`, dịch các phần tử đứng trước lớn hơn `current_item` sang phải 1 ô, rồi đặt `current_item` vào ô trống.
- **B4:** Sắp xếp `copy_b` bằng Insertion sort tương tự B3.
- **B5:** Duyệt `idx` từ `0` đến `n - 1`: nếu `copy_a[idx] != copy_b[idx]` thì trả về `False`.
- **B6:** Hết vòng lặp không phát hiện lệch → trả về `True`.

### Lưu đồ giải pháp 2
```mermaid
flowchart TD
    A["Bắt đầu same_items_v2(cart_a, cart_b)"] --> B{"len(cart_a) == len(cart_b)?"}
    B -- "Không" --> C["Trả về False"]
    B -- "Có" --> D["Tạo copy_a = cart_a[:], copy_b = cart_b[:]"]
    D --> E["Insertion sort trên copy_a và copy_b"]
    E --> F["Duyệt idx = 0..n-1: copy_a[idx] == copy_b[idx]?"]
    F -- "Có cặp khác nhau" --> C
    F -- "Tất cả đều khớp" --> G["Trả về True"]
```

## 4. Số phép so sánh và số đo

Thiết lập đo:
- **Giỏ gần xếp theo mã:** `cart_a = ["SKU00000", ..., "SKU(n-1)"]`, `cart_b` giống `cart_a` nhưng đổi chỗ 1 cặp kề nhau (`b[10], b[11]`).
- **Giỏ xáo trộn:** hai bản xáo trộn ngẫu nhiên từ cùng danh sách `n` mã với hạt giống cố định `random.Random(16)`.
- **Thời gian:** đo bằng `timeit` (trung bình 3 lần với `n <= 1000`, 1 lần với `n = 2000`).

| Loại giỏ | n | Giải pháp 1 (`v1` — Selection sort) | Giải pháp 2 (`v2` — Insertion sort) |
|---|---:|---|---|
| Gần xếp theo mã | 500 | `250,000` phép so sánh — `33.646 ms` | `1,499` phép so sánh — `0.244 ms` |
| Gần xếp theo mã | 1.000 | `1,000,000` phép so sánh — `62.132 ms` | `2,999` phép so sánh — `0.269 ms` |
| Gần xếp theo mã | 2.000 | `4,000,000` phép so sánh — `249.846 ms` | `5,999` phép so sánh — `0.922 ms` |
| Xáo trộn (`seed=16`) | 500 | `250,000` phép so sánh — `14.324 ms` | `129,818` phép so sánh — `12.682 ms` |
| Xáo trộn (`seed=16`) | 1.000 | `1,000,000` phép so sánh — `71.613 ms` | `507,028` phép so sánh — `67.059 ms` |
| Xáo trộn (`seed=16`) | 2.000 | `4,000,000` phép so sánh — `1101.187 ms` | `2,044,906` phép so sánh — `240.435 ms` |

- **Kiểm chứng Bẫy 5:** `compare_carts` gọi 20 lần trên 2 giỏ `3.000` món gần xếp mất **`21.12 ms`** (`0.021s`, nhỏ hơn ngưỡng `1s` gần 50 lần).
- **Phiên bản Python, máy đo:** Python `3.14.6`, hệ điều hành `Windows 11 (10.0.26300)`, CPU `Intel64 Family 6 Model 186 Stepping 2` (16 luồng).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`v1` — Selection sort) | Giải pháp 2 (`v2` — Insertion sort) |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất: $O(n^2)$; Xấu nhất: $O(n^2)$ | Tốt nhất: $O(n)$ (gần xếp sẵn); Xấu nhất: $O(n^2)$ (đảo ngược hoàn toàn) |
| Bộ nhớ phụ (Big-O) | $O(n)$ (lưu 2 bản sao `copy_a`, `copy_b`) | $O(n)$ (lưu 2 bản sao `copy_a`, `copy_b`) |
| Kết quả đo | Với `n = 2000` gần xếp: `4,000,000` so sánh (`~250 ms`); xáo trộn: `4,000,000` so sánh (`~1101 ms`) | Với `n = 2000` gần xếp: `5,999` so sánh (`~0.92 ms`, nhanh hơn **~271 lần**); xáo trộn: `2,044,906` so sánh (`~240 ms`, nhanh hơn **~4.6 lần**) |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu, 2 vòng `for` cố định, ít nhánh điều kiện | Rất gọn và dễ hiểu, chỉ 1 vòng `for` kết hợp 1 vòng `while` dịch chuyển |
| Phù hợp bối cảnh | **Kém phù hợp:** không tận dụng được tính gần xếp của giỏ sỉ Lazada, dễ gây nghẽn hàng chờ khi có hàng triệu lượt đối soát | **Rất phù hợp:** tận dụng triệt để dữ liệu gần xếp theo mã, chạy $O(n)$ trên giỏ sỉ hàng nghìn món và đạt chuẩn Bẫy 5 |

## 6. Lựa chọn và lý do

- **Giải pháp được chọn cho `compare_carts`:** **Giải pháp 2 (`same_items_v2` — Insertion sort trên bản sao)**.
- **Lý do dựa trên bảng so sánh:**
  1. Cùng bộ nhớ phụ $O(n)$ và độ dễ đọc tương đương `v1`, nhưng `v2` thích ứng với dữ liệu đầu vào gần xếp theo mã — đặc trưng thực tế của giỏ hàng Lazada.
  2. Trên thực nghiệm với `n = 2000` món gần xếp, `v2` giảm số phép so sánh từ `4,000,000` xuống còn `5,999` và thời gian từ `~250 ms` xuống `~0.92 ms`; nhờ đó đạt dễ dàng Bẫy 5 (`21.12 ms` cho 20 lần đối soát 3.000 món).
- **Nếu giỏ luôn xáo trộn hoàn toàn thì lựa chọn có đổi không, vì sao?**
  - **Không đổi** (vẫn chọn `v2` trong phạm vi 2 giải pháp này), vì ngay cả trên dữ liệu xáo trộn ngẫu nhiên, Insertion sort chỉ thực hiện trung bình khoảng $n^2/4$ phép so sánh (một nửa so với $n^2/2$ cố định của Selection sort) và thực tế đo ở `n = 2000` xáo trộn `v2` vẫn nhanh hơn `v1` tới ~4.6 lần (`240 ms` so với `1101 ms`).
  - *(Lưu ý mở rộng:* nếu bỏ ràng buộc môn học và giỏ lớn luôn xáo trộn hoàn toàn, trong sản phẩm thực tế ta sẽ chuyển sang thuật toán $O(n \log n)$ như Timsort/Merge sort hoặc đếm tần suất bằng bảng băm $O(n)$ để không bị chạm trần $O(n^2)$.)

## 7. Chạy tay

Cặp giỏ ở dòng thứ hai của kịch bản:
- `cart_a = ["SKU101", "SKU101", "SKU203"]`
- `cart_b = ["SKU101", "SKU203", "SKU203"]`

### Chạy tay Giải pháp 1 (`same_items_v1` — Selection sort)
1. Kiểm tra độ dài: `3 == 3` → tạo bản sao `copy_a`, `copy_b`.
2. **Selection sort trên `copy_a = ["SKU101", "SKU101", "SKU203"]`:**
   - `i = 0`: so sánh `copy_a[1] < copy_a[0]` (`"SKU101" < "SKU101"` → False, 1 phép), `copy_a[2] < copy_a[0]` (`"SKU203" < "SKU101"` → False, 2 phép). Không đổi chỗ.
   - `i = 1`: so sánh `copy_a[2] < copy_a[1]` (`"SKU203" < "SKU101"` → False, 3 phép). Không đổi chỗ.
   - Kết quả trung gian: `copy_a = ["SKU101", "SKU101", "SKU203"]` (3 phép so sánh).
3. **Selection sort trên `copy_b = ["SKU101", "SKU203", "SKU203"]`:**
   - `i = 0`: so sánh `copy_b[1] < copy_b[0]` (False, 1 phép), `copy_b[2] < copy_b[0]` (False, 2 phép). Không đổi chỗ.
   - `i = 1`: so sánh `copy_b[2] < copy_b[1]` (`"SKU203" < "SKU203"` → False, 3 phép). Không đổi chỗ.
   - Kết quả trung gian: `copy_b = ["SKU101", "SKU203", "SKU203"]` (3 phép so sánh).
4. **So sánh từng cặp phần tử:**
   - `idx = 0`: `"SKU101" != "SKU101"` → False (khớp, 1 phép).
   - `idx = 1`: `"SKU101" != "SKU203"` → True (lệch, 2 phép) → dừng ngay và trả về `False`.
- **Tổng số phép so sánh của `v1`:** `3 + 3 + 2 = 8` phép so sánh → kết quả: `False` (`Lệch món: cần đồng bộ lại`).

### Chạy tay Giải pháp 2 (`same_items_v2` — Insertion sort)
1. Kiểm tra độ dài: `3 == 3` → tạo bản sao `copy_a`, `copy_b`.
2. **Insertion sort trên `copy_a = ["SKU101", "SKU101", "SKU203"]`:**
   - `i = 1` (`current = "SKU101"`): so sánh `copy_a[0] > "SKU101"` (`"SKU101" > "SKU101"` → False, 1 phép), dừng vòng `while`.
   - `i = 2` (`current = "SKU203"`): so sánh `copy_a[1] > "SKU203"` (`"SKU101" > "SKU203"` → False, 2 phép), dừng vòng `while`.
   - Kết quả trung gian: `copy_a = ["SKU101", "SKU101", "SKU203"]` (2 phép so sánh).
3. **Insertion sort trên `copy_b = ["SKU101", "SKU203", "SKU203"]`:**
   - `i = 1` (`current = "SKU203"`): so sánh `copy_b[0] > "SKU203"` (`"SKU101" > "SKU203"` → False, 1 phép), dừng vòng `while`.
   - `i = 2` (`current = "SKU203"`): so sánh `copy_b[1] > "SKU203"` (`"SKU203" > "SKU203"` → False, 2 phép), dừng vòng `while`.
   - Kết quả trung gian: `copy_b = ["SKU101", "SKU203", "SKU203"]` (2 phép so sánh).
4. **So sánh từng cặp phần tử:**
   - `idx = 0`: `"SKU101" != "SKU101"` → False (khớp, 1 phép).
   - `idx = 1`: `"SKU101" != "SKU203"` → True (lệch, 2 phép) → dừng ngay và trả về `False`.
- **Tổng số phép so sánh của `v2`:** `2 + 2 + 2 = 6` phép so sánh → kết quả: `False` (`Lệch món: cần đồng bộ lại`).
