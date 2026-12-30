"""Gộp mã khách iVIVU. Chạy trực tiếp tệp để kiểm chứng và đo thời gian."""
import timeit
from statistics import median


# Bản gốc chỉ dùng làm đối chứng.
def merge_guests_old(first, second):
    """Gộp hai danh sách mã khách, bỏ mã trùng, giữ thứ tự xuất hiện đầu tiên."""
    result = []
    for code in first + second:
        if code not in result:
            result.append(code)
    return result


def count_shared_old(first, second):
    """Số khách có mặt ở cả hai danh sách."""
    count = 0
    for code in first:
        if code in second:
            count += 1
    return count


def normalize(code):
    return code.strip().upper()


def merge_guests(first, second):
    """Giữ thứ tự gặp lần đầu, ưu tiên đại lý thứ nhất."""
    result = []
    seen = set()
    for agency in (first, second):
        for item in agency:
            code = normalize(item)
            if code not in seen:
                seen.add(code)
                result.append(code)
    return result


def count_shared(first, second):
    """Đếm mỗi khách chung một lần, kể cả khi cả hai bên đều ghi lặp."""
    remaining = set()
    for item in first:
        remaining.add(normalize(item))

    count = 0
    for item in second:
        code = normalize(item)
        if code in remaining:
            count += 1
            # Mã đã đối soát sẽ không được đếm lần thứ hai.
            remaining.remove(code)
    return count


def summary(first, second):
    """Dòng tổng kết cho điều phối viên đoàn."""
    return f"Gộp: {len(merge_guests(first, second))} khách | Trùng giữa hai đại lý: {count_shared(first, second)}"


def check_cases():
    """Mỗi bộ gồm hai danh sách, danh sách gộp dự kiến và số khách chung."""
    cases = [
        ([" kh01 "], ["KH01"], ["KH01"], 1),
        (["KH02"], ["kh02"], ["KH02"], 1),
        (["KH03", "KH03"], ["KH03"], ["KH03"], 1),
        (["KH04"], ["KH04", "KH04"], ["KH04"], 1),
        (["B", "A", "B"], ["C", "A"], ["B", "A", "C"], 1),
        ([], [], [], 0),
        ([], [" x ", "X"], ["X"], 0),
        (["A", "A", "B"], ["B", "A", "B"], ["A", "B"], 2),
    ]
    for i, (first, second, expected, shared) in enumerate(cases, 1):
        before = first.copy(), second.copy()
        old = merge_guests_old(first, second), count_shared_old(first, second)
        new = merge_guests(first, second), count_shared(first, second)
        print(f"TH{i}: dự kiến {(expected, shared)!r} | AI {old!r} | sau sửa {new!r}")
        assert new == (expected, shared), f"Sai kết quả TH{i}"
        assert before == (first, second), f"Đầu vào bị thay đổi ở TH{i}"


def measure_ms(func, first, second):
    times = timeit.repeat(lambda: func(first, second), repeat=3, number=1)
    return median(times) * 1000


def benchmark():
    """Đo merge_guests trên hai dãy mã khác nhau, không tính thời gian tạo dữ liệu."""
    rows = []
    for n in (2000, 4000, 8000, 60000):
        first = [f"KH{i:06d}" for i in range(n)]
        second = [f"KH{i:06d}" for i in range(n, 2 * n)]
        if n == 60000:
            # Ngoại suy theo n bình phương từ mốc 8.000.
            old_ms = rows[-1][1] * (n / rows[-1][0]) ** 2
        else:
            old_ms = measure_ms(merge_guests_old, first, second)
            assert merge_guests_old(first, second) == first + second

        new_ms = measure_ms(merge_guests, first, second)
        assert merge_guests(first, second) == first + second
        rows.append((n, old_ms, new_ms))

    shared_ms = measure_ms(count_shared, first, second)
    assert count_shared(first, second) == 0
    assert count_shared(first, first) == len(first)
    return rows, shared_ms


def show_benchmark():
    rows, shared_ms = benchmark()
    print("n | AI (ms) | tỉ lệ AI | sửa (ms) | tỉ lệ sửa")
    for i, (n, old_ms, new_ms) in enumerate(rows):
        old_ratio = new_ratio = "-"
        if i > 0:
            old_ratio = f"{old_ms / rows[i-1][1]:.2f}x"
            new_ratio = f"{new_ms / rows[i-1][2]:.2f}x"
        note = " (ước lượng)" if n == 60000 else ""
        print(f"{n} | {old_ms:.3f}{note} | {old_ratio} | {new_ms:.3f} | {new_ratio}")
    print(f"count_shared với 60.000 mã mỗi bên: {shared_ms:.3f} ms")
    print("Cả hai hàm dưới 2 giây:", max(rows[-1][2], shared_ms) < 2000)


if __name__ == "__main__":
    first = ["KH07", "KH11", "KH20", "KH07"]
    second = ["KH11", "KH35", "KH20"]
    print(merge_guests(first, second))
    print(count_shared(first, second))
    print(summary(first, second))
    check_cases()
    show_benchmark()
