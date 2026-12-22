"""Đối soát giỏ hàng giữa ứng dụng và trang web Lazada."""



def same_items_v1(cart_a, cart_b):
    """Giải pháp 1: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ."""
    # Ghép từng món với một vị trí chưa dùng. Tối đa O(n²) thời gian, O(n) bộ nhớ.
    if len(cart_a) != len(cart_b):
        return False

    used = [False] * len(cart_b)
    for item in cart_a:
        found = False
        for j in range(len(cart_b)):
            if not used[j] and item == cart_b[j]:
                used[j] = True
                found = True
                break

        if not found:
            return False

    return True


def _insertion_sort(items):
    """Sắp xếp bản sao theo mã tăng dần."""
    # Dịch các mã lớn hơn sang phải. O(n) khi đã xếp, xấu nhất O(n²), bộ nhớ O(1).
    for i in range(1, len(items)):
        item = items[i]
        j = i - 1
        while j >= 0 and items[j] > item:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = item


def same_items_v2(cart_a, cart_b):
    """Giải pháp 2: True nếu hai giỏ có đúng các món như nhau (kể cả số lần), không xét thứ tự; không sửa hai giỏ."""
    # Xếp hai bản sao rồi so từng vị trí. O(n) đến O(n²) thời gian, O(n) bộ nhớ.
    if len(cart_a) != len(cart_b):
        return False

    app = cart_a.copy()
    web = cart_b.copy()
    _insertion_sort(app)
    _insertion_sort(web)

    for i in range(len(app)):
        if app[i] != web[i]:
            return False
    return True


def compare_carts(cart_a, cart_b):
    """Dòng kết quả đối soát, dùng giải pháp đã chọn."""
    # Lệch độ dài trả ngay. Cùng độ dài dùng giải pháp 2, tối đa O(n²), bộ nhớ O(n).
    n = len(cart_a)
    m = len(cart_b)
    if n != m:
        return f"Lệch số món: ứng dụng {n}, web {m}"

    if same_items_v2(cart_a, cart_b):
        return f"Khớp {n} món"
    return "Lệch món: cần đồng bộ lại"


if __name__ == "__main__":
    app = ["SKU203", "SKU101", "SKU101", "SKU450", "SKU377"]
    web = ["SKU101", "SKU377", "SKU203", "SKU450", "SKU101"]
    print(compare_carts(app, web), same_items_v1(app, web), same_items_v2(app, web))
    print(compare_carts(["SKU101", "SKU101", "SKU203"], ["SKU101", "SKU203", "SKU203"]))
    print(compare_carts(app, web[:4]))
    print(compare_carts([], []))
    print("Giỏ ứng dụng:", app)

