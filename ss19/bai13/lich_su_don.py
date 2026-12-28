"""Tra lịch sử đơn của khách GHN trên list đã xếp theo (mã khách, thời điểm): tìm nhị phân theo khóa tự viết."""


def lower_bound(items, key, value):
    """Chỉ số nhỏ nhất i có key(items[i]) >= value, hoặc len(items); items đã xếp tăng theo key."""
    left = 0
    right = len(items) - 1
    ket_qua = len(items)

    while left <= right:
        mid = (left + right) // 2

        # Giữ cả khóa bằng value để tìm vị trí đầu nhóm.
        if key(items[mid]) >= value:
            ket_qua = mid
            right = mid - 1
        else:
            left = mid + 1

    return ket_qua


def upper_bound(items, key, value):
    """Chỉ số nhỏ nhất i có key(items[i]) > value, hoặc len(items); items đã xếp tăng theo key."""
    left = 0
    right = len(items) - 1
    ket_qua = len(items)

    while left <= right:
        mid = (left + right) // 2

        # Bỏ qua khóa bằng value để tìm vị trí ngay sau nhóm.
        if key(items[mid]) > value:
            ket_qua = mid
            right = mid - 1
        else:
            left = mid + 1

    return ket_qua


def by_customer(order):
    """Có sẵn. Khóa mã khách của một đơn."""
    return order["khach"]


def by_customer_time(order):
    """Có sẵn. Khóa (mã khách, thời điểm) của một đơn."""
    return (order["khach"], order["luc"])


def orders_of(orders, customer):
    """List mã đơn của khách theo thứ tự thời gian; không có thì list rỗng."""
    left = lower_bound(orders, by_customer, customer)
    right = upper_bound(orders, by_customer, customer)
    return [order["ma"] for order in orders[left:right]]


def orders_in_period(orders, customer, start, end):
    """List mã đơn của khách có thời điểm trong [start, end); khoảng sai trả thông báo."""
    if start > end:
        return f"Khoảng thời gian không hợp lệ: {start} - {end}"

    left = lower_bound(orders, by_customer_time, (customer, start))
    # Dừng trước đơn đầu tiên có thời điểm bằng end.
    right = lower_bound(orders, by_customer_time, (customer, end))
    return [order["ma"] for order in orders[left:right]]


def summary(orders, customer):
    """Dòng tóm tắt cho tổng đài: số đơn, đơn đầu tiên, đơn gần nhất."""
    left = lower_bound(orders, by_customer, customer)
    right = upper_bound(orders, by_customer, customer)

    if left == right:
        return f"{customer}: không có đơn"

    count = right - left
    first = orders[left]["ma"]
    last = orders[right - 1]["ma"]
    return f"{customer}: {count} đơn, đầu tiên {first}, gần nhất {last}"


if __name__ == "__main__":
    orders = [
        {"khach": "KH01", "luc": "2026-12-01 08:10", "ma": "GH501"},
        {"khach": "KH03", "luc": "2026-11-28 14:00", "ma": "GH322"},
        {"khach": "KH03", "luc": "2026-12-01 09:30", "ma": "GH507"},
        {"khach": "KH03", "luc": "2026-12-02 10:05", "ma": "GH611"},
        {"khach": "KH05", "luc": "2026-12-02 07:45", "ma": "GH605"},
        {"khach": "KH07", "luc": "2026-11-30 16:20", "ma": "GH455"},
        {"khach": "KH07", "luc": "2026-12-02 11:00", "ma": "GH620"},
    ]
    for customer in ["KH03", "KH07", "KH04", "KH00", "KH09"]:
        print(summary(orders, customer))
    print(orders_in_period(orders, "KH03", "2026-12-01 00:00", "2026-12-02 10:05"))
    print(orders_in_period(orders, "KH03", "2026-12-01 00:00", "2026-12-03 00:00"))
    print(orders_in_period(orders, "KH03", "2026-12-03", "2026-12-01"))

