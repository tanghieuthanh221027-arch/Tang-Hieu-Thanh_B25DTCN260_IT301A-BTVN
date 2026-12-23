"""Báo cáo mẫu máy bán chạy của FPT Shop: viết lại hàm cũ chậm, giữ nguyên kết quả."""
import random
import timeit


def make_sales():
    """Có sẵn. Dữ liệu mẫu: các dòng bán (mã mẫu máy, số lượng dạng chữ) theo thứ tự hóa đơn."""
    return [("IP15-128", "2"), ("SS-A55", "1"), ("ip15-128", "1"), ("RN13", "x"), ("SS-A55", "2"),
            ("", "1"), ("OPPO-A3", "3"), ("RN13", "0"), ("RN13", "1")]


def slow_report(sales):
    """Có sẵn. Bản cũ (đúng nhưng chậm): dòng báo cáo theo số máy giảm dần, cùng số theo mã; rồi các dòng bỏ qua."""
    units, skipped = [], []
    for k, (model, qty) in enumerate(sales, 1):
        m, q = model.strip().upper(), qty.strip()
        if not m:
            skipped.append("Bỏ qua dòng %d: mã máy trống" % k)
        elif not q.isdigit() or int(q) == 0:
            skipped.append("Bỏ qua dòng %d: số lượng '%s' không hợp lệ" % (k, qty))
        else:
            units.extend([m] * int(q))  # mỗi máy bán ra là một phần tử
    rows = []
    for m in units:
        if all(r[0] != m for r in rows):
            rows.append([m, units.count(m)])  # đếm lại cả list cho mỗi mẫu máy
    for i in range(len(rows) - 1):  # Bubble sort không có cờ
        for j in range(len(rows) - 1 - i):
            a, b = rows[j], rows[j + 1]
            if (-a[1], a[0]) > (-b[1], b[0]):
                rows[j], rows[j + 1] = b, a
    return ["%d. %s: %d máy" % (k, m, c) for k, (m, c) in enumerate(rows, 1)] + skipped


def rank_models(rows, skipped):
    """Chèn từng cặp (-tổng, mã) vào đúng vị trí trong phần đã xếp."""
    for i in range(1, len(rows)):
        key = rows[i]
        j = i - 1
        while j >= 0 and rows[j] > key:
            rows[j + 1] = rows[j]
            j -= 1
        rows[j + 1] = key

    result = []
    for rank, (negative_total, model) in enumerate(rows, 1):
        result.append(f"{rank}. {model}: {-negative_total} máy")
    result.extend(skipped)
    return result


def sales_report(sales):
    """Bản mới: cùng kết quả với slow_report trên mọi đầu vào, nhanh hơn nhiều."""
    totals = {}
    skipped = []
    for k, (model, qty) in enumerate(sales, 1):
        code = model.strip().upper()
        q = qty.strip()
        if not code:
            skipped.append(f"Bỏ qua dòng {k}: mã máy trống")
            continue

        # Giữ chuỗi ban đầu để thông báo lỗi khớp với hóa đơn.
        try:
            quantity = int(q) if q.isdigit() else 0
        except ValueError:
            quantity = 0
        if quantity == 0:
            skipped.append(f"Bỏ qua dòng {k}: số lượng '{qty}' không hợp lệ")
            continue
        totals[code] = totals.get(code, 0) + quantity

    rows = [(-total, code) for code, total in totals.items()]
    return rank_models(rows, skipped)


def add_sale(sales, model, qty):
    """Có sẵn. Thêm một dòng bán (chưa kiểm tra, báo cáo sẽ kiểm tra); trả số dòng."""
    sales.append((model, qty))
    return len(sales)


def make_data(n, rng):
    """Tạo n dòng từ 50 mã mẫu, mỗi dòng bán từ 1 đến 5 máy."""
    data = []
    for _ in range(n):
        model = f"M{rng.randrange(50):02d}"
        qty = str(rng.randint(1, 5))
        data.append((model, qty))
    return data


def benchmark(sizes=(500, 1000, 2000)):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới): n dòng bán ngẫu nhiên của 50 mẫu máy (hạt giống 10)."""
    result = []
    rng = random.Random(10)
    for n in sizes:
        data = make_data(n, rng)
        old_ms = timeit.timeit(lambda: slow_report(data), number=1) * 1000
        new_ms = timeit.timeit(lambda: sales_report(data), number=1) * 1000
        result.append((n, old_ms, new_ms))
    return result

