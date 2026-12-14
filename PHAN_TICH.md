# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem giá khuyến mãi** | Chọn `'1'` (`str`) | Dòng `Công thức: <công thức>` và 3 dòng `<mã> \| <tên> \| <giá gốc> -> <giá KM>` (định dạng tiền `250.000đ`). | Không có bẫy nhập liệu riêng; luôn tính đúng theo công thức hợp lệ đang lưu (`shop.formula`). |
| **2. Đổi công thức** | Chọn `'2'` (`str`), nhập công thức `text` (`str`, tự gom khoảng trắng thừa bằng `" ".join(text.split())`) | In `Đã áp dụng: <công thức đã chuẩn hóa>` và lưu vào `shop.formula`. | - **Bẫy 1 (Thứ tự toán hạng):** `5 3 -` tính `5 - 3 = 2`; `10 3 /` tính `10 // 3 = 3`.<br>- **Bẫy 2 (Thiếu/thừa toán hạng, rỗng):** `gia +`, `1 2`, `+`, `""` → giữ công thức cũ, in `Lỗi: Biểu thức không hợp lệ`.<br>- **Bẫy 3 (Phần lạ):** `%`, `-5` → giữ công thức cũ, in `Lỗi: Biểu thức không hợp lệ`.<br>- **Bẫy 4 (Chia cho 0):** `gia 0 /` → giữ công thức cũ, in `Lỗi: Không chia được cho 0`.<br>- **Bẫy 5 (Giá âm):** Ví dụ `gia 200000 -` làm SP03 (`120.000đ`) âm → giữ công thức cũ, in `Lỗi: Giá sau khuyến mãi của SP03 bị âm`. |
| **3. Thử công thức với một giá** | Chọn `'3'` (`str`), chọn giải pháp `'1'` hoặc `'2'` (`str`), nhập `text` (`str`) và `giá gốc` (`str` số nguyên không âm) | In `Kết quả: <số tiền>đ` (ví dụ `Kết quả: 501đ`). | - **Bẫy 5 (Menu phụ sai):** Nhập khác `'1'`, `'2'` (như `'x'`) → in `Lựa chọn không hợp lệ.` và quay ngay về menu chính.<br>- **Bẫy 5 (Giá gốc sai):** Nhập chữ (`abc`) hoặc số âm (`-50`) → in `Lỗi: Giá gốc phải là số nguyên không âm`.<br>- **Bẫy 2, 3, 4 (Công thức sai / chia 0):** `1 0 / +` báo `Lỗi: Không chia được cho 0`; `1 + 0 /` báo `Lỗi: Biểu thức không hợp lệ` theo đúng thứ tự trái sang phải. |
| **4. Đo so sánh hai giải pháp** | Chọn `'4'` (`str`), đo với `sizes = (1000, 2000, 4000)`, công thức `"gia" + n * " 1 +"`, `gia = 100` | In bảng 3 cột `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` làm tròn 1 chữ số thập phân. | Công thức dài `n = 4.000` (8.001 phần tử) cho thấy giải pháp 1 chậm đi bậc hai rõ rệt trong khi giải pháp 2 tăng tuyến tính nhẹ. |
| **5. Thoát** | Chọn `'5'` (`str`) | In `Đã lưu công thức. Tạm biệt!` và kết thúc chương trình. | Không có bẫy; thoát sạch không lỗi. |
| **Nhập menu chính sai** | Chuỗi khác `'1'..'5'` (ví dụ `'x'`, `''`) | *(Không có trường hợp hợp lệ)* | - **Bẫy 5 (Menu chính sai):** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và tiếp tục vòng lặp menu. |

## 2. Luồng chương trình

1. Khởi tạo `shop = Shop()` với 3 sản phẩm mẫu (`SP01`, `SP02`, `SP03`) và công thức mặc định `"gia"`.
2. Vòng lặp `while True`:
   - Gọi `show_menu()` in 5 lựa chọn.
   - Đọc lựa chọn `choice` (nếu `EOFError` thì thoát vòng lặp an toàn).
   - **Chọn `1`:** Gọi `promo_prices(shop)` tính giá khuyến mãi từng sản phẩm bằng `eval_v2`, in công thức hiện tại và 3 dòng giá gốc `->` giá khuyến mãi qua `money()`.
   - **Chọn `2`:** Đọc `text`, gọi `set_formula(shop, text)`:
     - Chuẩn hóa khoảng trắng `" ".join(text.split())`.
     - Chạy `eval_v2` kiểm tra lần lượt trên cả 3 sản phẩm: nếu bất kỳ sản phẩm nào lỗi hoặc cho giá `< 0` thì ném `ValueError` tương ứng và **không** gán `shop.formula`.
     - Nếu cả 3 sản phẩm đều hợp lệ và `>= 0`, cập nhật `shop.formula` và in `Đã áp dụng: <công thức>`.
   - **Chọn `3`:** In menu phụ (`1. Giải pháp 1`, `2. Giải pháp 2`), đọc lựa chọn; nếu khác `'1'`/`'2'` thì in `Lựa chọn không hợp lệ.` và quay lại menu chính. Ngược lại đọc `công thức` và `giá gốc`, kiểm tra `giá gốc` là số nguyên không âm, gọi `eval_v1` hoặc `eval_v2` trong `try/except ValueError` để in kết quả hoặc `Lỗi: <thông báo>`.
   - **Chọn `4`:** Gọi `benchmark((1000, 2000, 4000))` và in bảng thời gian chạy (ms).
   - **Chọn `5`:** In `Đã lưu công thức. Tạm biệt!` và `break`.
   - **Khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Hai giải pháp

### Giải pháp 1
- **Ý tưởng:** Tách chuỗi thành danh sách `tokens` qua `to_tokens(text, price)`. Lặp lại cho đến khi `len(tokens) == 1`: tìm toán tử đầu tiên từ trái sang phải (chỉ số `op_index`); nếu không có toán tử nào (thừa toán hạng) hoặc `op_index < 2` (thiếu toán hạng) thì báo `Biểu thức không hợp lệ`; ngược lại tính `apply(op, tokens[op_index - 2], tokens[op_index - 1])` rồi ghép thành danh sách mới `tokens[:op_index - 2] + [result] + tokens[op_index + 1:]`. Cuối vòng lặp kiểm tra nếu phần tử duy nhất còn lại vẫn là toán tử (ví dụ `"+"`) thì báo `Biểu thức không hợp lệ`.
- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:**
  - `tokens` ban đầu (9 phần tử): `[1000, 3, '+', 2, '*', 1, '-', 4, '/']`
  - Vòng 1: toán tử đầu tiên `'+'` tại `op_index = 2` → tính `1000 + 3 = 1003` → `[1003, 2, '*', 1, '-', 4, '/']`
  - Vòng 2: toán tử đầu tiên `'*'` tại `op_index = 2` → tính `1003 * 2 = 2006` → `[2006, 1, '-', 4, '/']`
  - Vòng 3: toán tử đầu tiên `'-'` tại `op_index = 2` → tính `2006 - 1 = 2005` → `[2005, 4, '/']`
  - Vòng 4: toán tử đầu tiên `'/'` tại `op_index = 2` → tính `2005 // 4 = 501` → `[501]`
  - Còn 1 số nguyên → kết quả **`501`**.
- **Mã giả:**
  ```text
  tokens <- to_tokens(text, price)
  while len(tokens) > 1:
      op_index <- vị trí đầu tiên có tokens[i] là toán tử (hoặc -1)
      if op_index == -1 or op_index < 2:
          báo ValueError(INVALID)
      res <- apply(tokens[op_index], tokens[op_index - 2], tokens[op_index - 1])
      tokens <- tokens[0 : op_index - 2] + [res] + tokens[op_index + 1 : cuối]
  if tokens[0] là toán tử:
      báo ValueError(INVALID)
  return tokens[0]
  ```
- **Số phần tử bị duyệt, chép theo số phần `n` của công thức:**
  - Gọi `n = 2k + 1` là tổng số phần tử (với `k = (n - 1) / 2` toán tử).
  - Sau khi tách `n` token, mỗi lần rút gọn một toán tử ở bước `j` (`1..k`) tạo ra danh sách mới có độ dài `n - 2j + 1`, phải **sao chép** toàn bộ `n - 2j + 1` phần tử còn lại.
  - Tổng số phần tử bị chép là $\sum_{j=1}^{k} (n - 2j + 1) = k(k + 1) = \frac{n^2 - 1}{4} = \Theta(n^2)$.
  - Số phần tử bị duyệt để tìm toán tử đầu tiên tối thiểu là $3k = \Theta(n)$ (dạng `a b + c + ...`), tối đa lên tới $\Theta(n^2)$ (dạng các số dồn về đầu `a b c ... + +`), nên tổng chi phí thời gian là **$O(n^2)$**.

### Giải pháp 2
- **Ý tưởng:** Dùng ngăn xếp (`stack`, cài bằng `list` trong Python) để đánh giá biểu thức hậu tố trong **đúng một lượt duyệt** từ trái sang phải: gặp số thì `push` (`append`) vào `stack`; gặp toán tử thì kiểm tra `len(stack) >= 2` (không đủ thì báo `Biểu thức không hợp lệ`), `pop` hai lần (`b` lấy trước là toán hạng phải, `a` lấy sau là toán hạng trái), tính `apply(op, a, b)` rồi `push` kết quả vào `stack`. Hết danh sách, `stack` phải còn đúng 1 phần tử; nếu khác 1 (thừa toán hạng) thì báo `Biểu thức không hợp lệ`.
- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:**
  1. `1000` → `stack = [1000]`
  2. `3` → `stack = [1000, 3]`
  3. `'+'` → `b = 3, a = 1000` → `1000 + 3 = 1003` → `stack = [1003]`
  4. `2` → `stack = [1003, 2]`
  5. `'*'` → `b = 2, a = 1003` → `1003 * 2 = 2006` → `stack = [2006]`
  6. `1` → `stack = [2006, 1]`
  7. `'-'` → `b = 1, a = 2006` → `2006 - 1 = 2005` → `stack = [2005]`
  8. `4` → `stack = [2005, 4]`
  9. `'/'` → `b = 4, a = 2005` → `2005 // 4 = 501` → `stack = [501]`
  - Hết token, `len(stack) == 1` → kết quả **`501`**.
- **Mã giả:**
  ```text
  tokens <- to_tokens(text, price)
  stack <- []
  for token in tokens:
      if token là số nguyên:
          stack.append(token)
      else:
          if len(stack) < 2:
              báo ValueError(INVALID)
          b <- stack.pop()
          a <- stack.pop()
          stack.append(apply(token, a, b))
  if len(stack) != 1:
      báo ValueError(INVALID)
  return stack[0]
  ```
- **Số phần tử bị duyệt, chép theo số phần `n` của công thức:**
  - Tách `n` token (1 lượt duyệt & chép `n` phần tử).
  - Vòng lặp đánh giá duyệt mỗi phần tử trong `tokens` **đúng 1 lần** (`n` bước); mỗi toán hạng được `append` vào đỉnh stack 1 lần và `pop` ra 1 lần (tối đa `n` thao tác $O(1)$ ở cuối list, không bao giờ phải dịch chuyển hay sao chép phần còn lại của danh sách).
  - Tổng số phần tử duyệt/xử lý tỉ lệ tuyến tính: **$\Theta(n)$**, độ phức tạp thời gian **$O(n)$**.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$; ở `n = 4.000` toán tử (8.001 phần) mất `35.5 ms`. | $O(n)$; ở `n = 4.000` toán tử mất `1.4 ms` (nhanh hơn **~25 lần**); `200.001` phần chỉ mất ~`36.7 ms` (< 1 giây). |
| Bộ nhớ phụ | Tạo mới list sau mỗi phép tính (đỉnh điểm giữ bản sao kích thước $O(n)$ rồi giải phóng); tổng lượng cấp phát rác tạm thời lên tới $O(n^2)$. | Giữ thêm `stack` có kích thước tối đa bằng số toán hạng chưa rút gọn, tức $O(n)$ trong trường hợp xấu nhất (với biểu thức cộng dồn tuần tự chỉ cần kích thước $O(1)$ = 2 phần tử). |
| Độ dễ đọc | Trực quan giống cách học sinh rút gọn dần biểu thức trên giấy, nhưng phải xử lý chỉ số `op_index - 2`, cắt ghép slice và kiểm tra trường hợp biên cuối vòng lặp. | Ngắn gọn, tự nhiên, đúng mô hình chuẩn của ký pháp hậu tố (RPN stack). |
| Dễ bảo trì | Kém hơn nếu mở rộng thêm toán tử một ngôi hoặc hàm nhiều tham số vì thao tác cắt ghép chỉ số `op_index - 2 .. op_index + 1` dễ sai lệch. | Rất dễ mở rộng (chỉ cần thêm nhánh `pop` đúng số lượng đối số của toán tử/hàm mới). |
| Phù hợp công thức dài | Không phù hợp: khi hệ thống ghép nhiều chương trình khuyến mãi khiến `n` lên hàng nghìn hoặc hàng trăm nghìn, thời gian tăng theo bình phương gây treo/chậm. | Hoàn toàn phù hợp: thời gian tăng tuyến tính ổn định, xử lý mượt công thức hàng trăm nghìn phần tử trong vài chục mili-giây. |

Phiên bản Python, máy đo: Python 3.14.10, Linux x86_64, CPU AMD Ryzen 5 7520U with Radeon Graphics (8 CPUs).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 2.9 | 0.3 |
| 2.000 | 9.7 | 0.7 |
| 4.000 | 35.5 | 1.4 |

Lựa chọn và lý do: **Chọn Giải pháp 2 (`eval_v2` dùng ngăn xếp)** làm hàm tính chính cho hệ thống Haravan (`set_formula`, `promo_prices`) vì cho kết quả và thứ tự báo lỗi hoàn toàn trùng khớp với Giải pháp 1, mã nguồn gọn và dễ mở rộng, đồng thời đạt độ phức tạp $O(n)$ giúp xử lý công thức dài (kể cả khi hệ thống ghép nhiều chương trình khuyến mãi lên tới 200.001 phần tử) chỉ trong vài chục mili-giây thay vì tăng bậc hai $O(n^2)$.
