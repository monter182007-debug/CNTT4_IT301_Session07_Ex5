# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem sao kê gần nhất | k: chuỗi nhập từ bàn phím, chuyển sang số nguyên dương | In k giao dịch gần nhất mới nhất trước, dạng `<mã> \| <nội dung> \| <+/-tiền>` | k = 0, âm, chữ hoặc rỗng: `Lỗi: Số giao dịch phải là số nguyên dương`; k lớn hơn số giao dịch thì in tất cả |
| Ghi giao dịch | Nội dung dạng chuỗi; số tiền dạng chuỗi | Nội dung được bỏ khoảng trắng hai đầu, số tiền hợp lệ thì tạo mã mới và in `Đã ghi MBxxx: <+/-tiền>.` | Nội dung rỗng: `Lỗi: Nội dung không được để trống`; số tiền 0, `-0`, chữ, số thập phân, rỗng hoặc chỉ dấu: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| Quan sát dung lượng list | n: chuỗi nhập từ bàn phím, số nguyên từ 1 đến 100 | In tiêu đề `số phần tử \| getsizeof (byte)` rồi các mốc khi `sys.getsizeof` đổi | n ngoài 1–100, chữ, rỗng: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| Đo hai cách | Không nhập thêm dữ liệu | In tiêu đề `n \| insert(0) (ms) \| đọc từ cuối (ms)` và đo n = 20.000, 40.000, 80.000 | Không dừng nếu thao tác gặp lỗi |
| Thoát | Chọn `5` ở menu | In `Cảm ơn quý khách đã sử dụng MB Bank!` rồi kết thúc chương trình | Chọn menu không phải số 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo lịch sử mẫu bằng `make_txs()`.
2. In menu chính.
3. Đọc lựa chọn và tách chuỗi bằng `.strip()`.
4. Nếu chọn 1, kiểm tra k rồi gọi `latest_first(txs, k)` và in từng giao dịch.
5. Nếu chọn 2, đọc nội dung và số tiền rồi gọi `add_tx(txs, content, amount_text)`.
6. Nếu chọn 3, kiểm tra n rồi gọi `capacity_steps(n)` và in từng mốc.
7. Nếu chọn 4, gọi `benchmark(SIZES)` và in kết quả đo.
8. Nếu chọn 5, in lời cảm ơn và thoát vòng lặp.
9. Với lựa chọn sai, in thông báo menu sai và quay lại bước 2.

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo:

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 155.17 | 10.72 |
| 40.000 | 549.69 | 13.92 |
| 80.000 | 2185.93 | 32.25 |

Hai mốc sao kê dài gấp đôi:

- Từ 20.000 đến 40.000: `statement_slow` tăng khoảng 3,54 lần; `latest_first` tăng khoảng 1,30 lần.
- Từ 40.000 đến 80.000: `statement_slow` tăng khoảng 3,98 lần; `latest_first` tăng khoảng 2,32 lần.

Mỗi giao dịch mới được chèn vào vị trí 0 nên các phần tử đang có phải dịch sang phải. Tổng số phần tử bị dịch khi n giao dịch là `n - 1 + n - 2 + ... + 1 = n * (n - 1) / 2`, tức `O(n²)`. Cách đọc chỉ mục từ cuối chỉ duyệt k phần tử nên thời gian là `O(k)`, riêng k >= n thì `O(n)`; thêm vào list kết quả dùng `append` nên thao tác trung bình của cách mới là `O(k)`.

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | 0 |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

Vì sao append tính trung bình vẫn nhanh:

`append` thường chỉ thêm phần tử vào ô nhớ đã cấp phát sẵn, nên phần lớn các lần thêm mất thời gian hằng. Khi vùng nhớ đầy, Python cấp phát một vùng mới lớn hơn và sao chép các phần tử cũ sang vùng mới. Việc này thỉnh thoảng tốn thời gian, nhưng số lần chép bị trải đều trên nhiều lần `append`; do đó chi phí trung bình tính trên mỗi phần tử vẫn là `O(1)`, còn thao tác từng lần có thể chậm bất ngờ.
