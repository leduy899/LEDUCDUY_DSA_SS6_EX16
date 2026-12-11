# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers: list[str]`, `k: int` | list mới đã xoay trái `k` bước (`k` âm: xoay phải) | rỗng → `[]`; `k = 0` hoặc `k = n` → bản sao y nguyên; `|k| > n` → lấy `k % n`; không sửa list gốc |
| `rotate_v2(drivers, k)` | `drivers: list[str]`, `k: int` | giống `rotate_v1` | giống `rotate_v1` |
| `next_round_message(drivers, k)` | `drivers: list[str]`, `k: int` | chuỗi `"Sau k lượt, tài xế ưu tiên: X, tiếp theo: Y, Z"` | rỗng → `"Chưa có tài xế nào trong hàng."`; một người → `"Sau k lượt, tài xế ưu tiên: X, tiếp theo: "` |

## 2. Giải pháp 1

Ý tưởng: chép `drivers` ra list mới, rồi lặp đúng `k % n` lần thao tác "lấy người đầu bằng `pop(0)`, đưa xuống cuối bằng `append`".

Minh họa trên ví dụ ở mục 1: `["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 7 ≡ 2`.
Lượt 1: An xuống cuối → `["Bình", "Chi", "Dũng", "Em", "An"]`.
Lượt 2: Bình xuống cuối → `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:

```text
n ← len(drivers)
nếu n = 0: trả về []
k ← k mod n
ket_qua ← bản sao của drivers
lặp k lần:
    ket_qua.append(ket_qua.pop(0))
trả về ket_qua
```

## 3. Giải pháp 2

Ý tưởng: cắt list tại vị trí `k % n`, rồi nối phần sau với phần trước bằng slicing `drivers[k:] + drivers[:k]`.

Minh họa trên ví dụ ở mục 1: `["An", "Bình", "Chi", "Dũng", "Em"]`, `k = 7 ≡ 2`.
`drivers[2:] = ["Chi", "Dũng", "Em"]`, `drivers[:2] = ["An", "Bình"]`.
Nối lại → `["Chi", "Dũng", "Em", "An", "Bình"]`.

Mã giả:

```text
n ← len(drivers)
nếu n = 0: trả về []
k ← k mod n
trả về drivers[k:] + drivers[:k]
```

## 4. Đo thời gian và số thao tác

Đo bằng `timeit`, `k = n − 1`, lấy thời gian nhỏ nhất.

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 10.000 | 0,093 | 0,000249 | 99.990.000 | 10.000 |
| 20.000 | 0,606 | 0,001614 | 399.980.000 | 20.000 |
| 40.000 | 3,463 | 0,007146 | 1.599.960.000 | 40.000 |

Số thao tác là số tham chiếu phải dịch: GP1 tính `(n − 1) + 1` mỗi lượt; GP2 tính số phần tử được chép trong hai lát cắt.

Phiên bản Python và máy đo: Python 3.14.5, macOS 12.7.6, Intel Core i5-5350U @ 1.80GHz.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(k·n) | O(n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | 40.000 tài xế mất ~3,5 giây | 40.000 tài xế mất ~0,007 giây |
| Dễ đọc, dễ bảo trì | Dễ hiểu, đúng mô tả thủ công | Ngắn gọn, dùng slicing quen thuộc |
| Phù hợp với bối cảnh | Không, 100.000 lượt sẽ quá 1 giây | Có, đáp ứng giới hạn 1 giây |

Giải pháp được chọn và lý do: chọn **giải pháp 2 (`rotate_v2`)** vì thời gian O(n) và chạy 100.000 tài xế, 99.999 lượt vẫn dưới 1 giây; giải pháp 1 chậm hơn hàng trăm lần khi dữ liệu lớn.

## 6. Chạy tay

Hàng 5 tài xế, `k = 7 ≡ 2` (vì `7 mod 5 = 2`).

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 0 | An, Bình, Chi, Dũng, Em | An, Bình, Chi, Dũng, Em |
| 1 | Bình, Chi, Dũng, Em, An (dịch 4 + đưa An xuống cuối) | Cắt tại vị trí 2: `[Chi, Dũng, Em]` + `[An, Bình]` |
| 2 | Chi, Dũng, Em, An, Bình (dịch 4 + đưa Bình xuống cuối) | Nối lại: Chi, Dũng, Em, An, Bình |
| Kết quả | Chi, Dũng, Em, An, Bình | Chi, Dũng, Em, An, Bình |

Số tham chiếu phải dịch: giải pháp 1 là 10 (5 mỗi lượt × 2 lượt), giải pháp 2 là 5 (3 + 2 phần tử khi cắt).
