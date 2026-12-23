"""Đối chiếu Counter với hai báo cáo và đo thời gian trên cùng dữ liệu."""
from collections import Counter
import random
import timeit

from ban_chay import make_sales, make_data, rank_models, sales_report, slow_report


def counter_report(sales):
    totals = Counter()
    skipped = []
    for k, (model, qty) in enumerate(sales, 1):
        code = model.strip().upper()
        q = qty.strip()
        if not code:
            skipped.append(f"Bỏ qua dòng {k}: mã máy trống")
            continue
        try:
            quantity = int(q) if q.isdigit() else 0
        except ValueError:
            quantity = 0
        if quantity == 0:
            skipped.append(f"Bỏ qua dòng {k}: số lượng '{qty}' không hợp lệ")
        else:
            totals[code] += quantity

    # most_common giữ thứ tự gặp khi bằng tổng. Chèn lại để phân hạng theo mã.
    rows = [(-total, code) for code, total in totals.most_common()]
    return rank_models(rows, skipped)


def check(data):
    before = data.copy()
    assert counter_report(data) == sales_report(data) == slow_report(data)
    assert data == before


def main():
    tie = [("B", "2"), ("A", "2")]
    print("most_common:", Counter({"B": 2, "A": 2}).most_common())
    print("Sau khi xét mã:", counter_report(tie))
    check(tie)
    check(make_sales())
    check([])
    check([(" ", "x"), ("a", " 2.5 "), (" A ", "01"), ("a", " 2 ")])
    rng = random.Random(100)
    for _ in range(300):
        data = []
        for _ in range(rng.randint(0, 15)):
            model = rng.choice(["a1", "A1", " b2 ", "C3", "", "d4"])
            qty = rng.choice(["1", "2", "0", "-1", "x", " 3 ", "10"])
            data.append((model, qty))
        check(data)
    print("Đạt 4 ca cố định và 300 bộ ngẫu nhiên.")

    rng = random.Random(10)
    print("n | bản cũ (ms) | dict (ms) | Counter (ms)")
    for n in (500, 1000, 2000):
        data = make_data(n, rng)
        check(data)
        times = []
        for report in (slow_report, sales_report, counter_report):
            ms = timeit.timeit(lambda: report(data), number=10) * 1000 / 10
            times.append(f"{ms:.3f}")
        print(n, *times, sep=" | ")


if __name__ == "__main__":
    main()
