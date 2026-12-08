# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Menu chính** | Lựa chọn `1`–`5` (`str`) | Chuyển sang chức năng tương ứng | Nhập ngoài `1`–`5` (chữ, số khác, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **1. Xem lộ trình** | Không có (chọn `1`) | Danh sách điểm dừng dạng `1. <điểm 1> -> 2. <điểm 2> -> ...` (hoặc `Lộ trình trống.` nếu rỗng) | Không có |
| **2. Chèn điểm dừng** | - Vị trí chèn `pos` (`str` ép `int`, từ `1` đến `n + 1`)<br>- Tên điểm dừng `name` (`str`, 1–40 ký tự) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | - `pos` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- `pos` ngoài `[1, n + 1]`: `Lỗi: Vị trí phải từ 1 đến <n + 1>`<br>- `name` rỗng/toàn dấu cách hoặc > 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| **3. Xóa điểm dừng** | Vị trí xóa `pos` (`str` ép `int`, từ `1` đến `n`) | `Đã xóa <tên> (dịch <k> điểm).` | - `pos` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- Lộ trình rỗng (`n = 0`) hoặc `pos` ngoài `[1, n]`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| **4. Sắp lại lộ trình** | - Menu phụ: `1` hoặc `2` (`str`)<br>- Nếu chọn `2`: vị trí `k` (`str` ép `int`, từ `1` đến `n`) | - Chọn `1`: `Đã đảo ngược (<số lần> lần đổi chỗ).`<br>- Chọn `2`: `Đã xoay (<số lần> lần đổi chỗ).` | - Menu phụ khác `1`, `2`: `Lựa chọn không hợp lệ.`<br>- `k` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`<br>- `k` ngoài `[1, n]`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| **5. Thoát** | Không có (chọn `5`) | `Chúc tài xế giao hàng thuận lợi!` và kết thúc chương trình | Không có |

---

## 2. Luồng chương trình

```text
BẮT ĐẦU
  Khởi tạo route = make_route()  # 5 điểm dừng mẫu
  LẶP VÔ HẠN:
    In menu chính (1-5)
    Đọc choice từ bàn phím
    NẾU choice == "1":
      NẾU route rỗng -> In "Lộ trình trống."
      NGƯỢC LẠI -> In chuỗi "1. route[0] -> 2. route[1] -> ..."
    NGƯỢC LẠI NẾU choice == "2":
      THỬ:
        pos = read_pos("Vị trí chèn: ")
        name = input("Tên điểm dừng: ")
        shifts = insert_stop(route, pos, name)
        In "Đã chèn vào vị trí {pos} (dịch {shifts} điểm)."
      BẮT LỖI ValueError as e:
        In "Lỗi: {e}"
    NGƯỢC LẠI NẾU choice == "3":
      THỬ:
        pos = read_pos("Vị trí xóa: ")
        deleted_name, shifts = remove_stop(route, pos)
        In "Đã xóa {deleted_name} (dịch {shifts} điểm)."
      BẮT LỖI ValueError as e:
        In "Lỗi: {e}"
    NGƯỢC LẠI NẾU choice == "4":
      In menu phụ (1. Đảo ngược lộ trình, 2. Bắt đầu từ điểm thứ k)
      Đọc sub_choice
      NẾU sub_choice == "1":
        swaps = reverse_route(route)
        In "Đã đảo ngược ({swaps} lần đổi chỗ)."
      NGƯỢC LẠI NẾU sub_choice == "2":
        THỬ:
          k = read_pos("Bắt đầu từ điểm thứ: ")
          swaps = rotate_route(route, k)
          In "Đã xoay ({swaps} lần đổi chỗ)."
        BẮT LỖI ValueError as e:
          In "Lỗi: {e}"
      NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ."
    NGƯỢC LẠI NẾU choice == "5":
      In "Chúc tài xế giao hàng thuận lợi!"
      THOÁT VÒNG LẶP
    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

---

## 3. Số điểm phải dịch

Xét danh sách có $n$ điểm dừng hiện tại (chỉ số 1-based từ $1$ đến $n$):

| Thao tác | Vị trí 1 | Giữa (vị trí $p$) | Cuối | Big-O |
|---|---|---|---|---|
| **Chèn** | $n$ điểm (dịch toàn bộ $n$ phần tử sang phải) | $n - p + 1$ điểm (dịch từ phần tử thứ $p$ đến $n$) | $0$ điểm (chèn ở vị trí $n + 1$, không dịch phần tử nào) | $O(n)$ |
| **Xóa** | $n - 1$ điểm (dịch từ phần tử thứ $2$ đến $n$ sang trái) | $n - p$ điểm (dịch từ phần tử thứ $p + 1$ đến $n$) | $0$ điểm (xóa ở vị trí $n$, chỉ `pop()` phần tử cuối) | $O(n)$ |

---

## 4. Xoay bằng ba lần đảo

Chạy tay `rotate_route(route, k=3)` trên 5 điểm mẫu:
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (chỉ số 0-based: $0..4$, cắt tại $k - 1 = 2$).

| Bước | Lộ trình sau bước |
|---|---|
| **Đảo đoạn đầu** (`reverse_range(route, 0, 1)`) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` (1 lần đổi chỗ) |
| **Đảo đoạn sau** (`reverse_range(route, 2, 4)`) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` (1 lần đổi chỗ) |
| **Đảo cả list** (`reverse_range(route, 0, 4)`) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` (2 lần đổi chỗ) |

### Giải thích thuật toán, số lần đổi chỗ và bộ nhớ phụ:
* **Vì sao ba lần đảo cho đúng kết quả:** Gọi lộ trình ban đầu là $A \cdot B$, trong đó $A$ gồm $k - 1$ phần tử đầu (`route[0..k-2]`) và $B$ gồm $n - k + 1$ phần tử còn lại (`route[k-1..n-1]`).
  1. Đảo đoạn $A$ thu được $A^R \cdot B$.
  2. Đảo đoạn $B$ thu được $A^R \cdot B^R$.
  3. Đảo toàn bộ mảng $(A^R \cdot B^R)^R = (B^R)^R \cdot (A^R)^R = B \cdot A$. Kết quả đưa toàn bộ đoạn $B$ lên đầu và đẩy đoạn $A$ xuống cuối mà vẫn bảo toàn thứ tự tương đối bên trong mỗi đoạn.
* **Số lần đổi chỗ theo $n$:**
  * Trường hợp $k = 1$: không cần xoay, mất $0$ lần đổi chỗ.
  * Trường hợp $1 < k \le n$: tổng số lần đổi chỗ là:
    $$\left\lfloor rac{k - 1}{2} 
ight
floor + \left\lfloor rac{n - k + 1}{2} 
ight
floor + \left\lfloor rac{n}{2} 
ight
floor  pprox n 	ext{ lần đổi chỗ}$$
    (Chẳng hạn với $n = 200.000, k = 100.001$: $50.000 + 50.000 + 100.000 = 200.000$ lần đổi chỗ; với $n = 5, k = 3$: $1 + 1 + 2 = 4$ lần đổi chỗ). Độ phức tạp thời gian là $O(n)$.
* **Bộ nhớ phụ so với cách cắt lát:**
  * **Ba lần đảo tại chỗ:** Chỉ dùng các biến chỉ số nguyên (`i`, `j`, `swaps`) và biến tạm khi hoán đổi phần tử $\Rightarrow$ bộ nhớ phụ $O(1)$.
  * **Cách cắt lát (`route[k-1:] + route[:k-1]`):** Phải cấp phát hai danh sách con trung gian và một danh sách kết quả mới có kích thước $n$ $\Rightarrow$ tốn $O(n)$ bộ nhớ phụ.