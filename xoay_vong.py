"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers.

    Ý tưởng: chép ra list mới rồi lặp đúng k lần "lấy đầu, đưa xuống cuối"
    bằng pop(0) và append. Thời gian O(k*n), bộ nhớ phụ O(n).
    """
    n = len(drivers)
    if n == 0:
        return []
    k %= n
    result = list(drivers)
    for _ in range(k):
        result.append(result.pop(0))
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai.

    Ý tưởng: chia list tại vị trí k % n rồi nối phần sau với phần trước
    bằng slicing. Thời gian O(n), bộ nhớ phụ O(n).
    """
    n = len(drivers)
    if n == 0:
        return []
    k %= n
    return drivers[k:] + drivers[:k]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn (rotate_v2)."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."
    order = rotate_v2(drivers, k)
    following = ", ".join(order[1:3])
    return f"Sau {k} lượt, tài xế ưu tiên: {order[0]}, tiếp theo: {following}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
