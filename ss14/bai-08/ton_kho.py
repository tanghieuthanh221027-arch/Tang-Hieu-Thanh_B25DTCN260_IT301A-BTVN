"""Sổ tồn kho theo mã SKU của Coolmate, hai giải pháp cùng giao diện."""
import timeit


class StockV1:
    """Giải pháp 1. Lỗi: "Không có mã <SKU>", "Không đủ hàng <SKU> (còn <k>)"."""

    def __init__(self):
        self._rows = []                        # list các cặp [sku, số lượng]

    def _find(self, sku):
        # Trả chính cặp đang lưu để có thể sửa số lượng tại chỗ.
        for row in self._rows:
            if row[0] == sku:
                return row
        return None

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        row = self._find(sku)
        if row is None:
            self._rows.append([sku, qty])
            return qty

        row[1] += qty
        return row[1]

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        row = self._find(sku)
        if row is None:
            raise ValueError(f"Không có mã {sku}")
        if qty > row[1]:
            raise ValueError(f"Không đủ hàng {sku} (còn {row[1]})")

        # Tồn về 0 vẫn giữ mã trong sổ.
        row[1] -= qty
        return row[1]

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        row = self._find(sku)
        if row is None:
            raise ValueError(f"Không có mã {sku}")
        return row[1]

    def size(self):
        """Số mã SKU khác nhau."""
        return len(self._rows)

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        return [(sku, qty) for sku, qty in self._rows]


class StockV2:
    """Giải pháp 2: bảng băm chaining tự cài (không dùng dict, set), giữ hệ số tải không quá 0,75."""

    def __init__(self):
        self._capacity = 8
        self._buckets = [[] for _ in range(8)]
        self._size = 0

    def _index(self, sku):
        # Băm theo thứ tự ký tự để kết quả ổn định giữa các lần chạy.
        value = 0
        for char in sku:
            value = (value * 131 + ord(char)) % self._capacity
        return value

    def _find(self, sku):
        for row in self._buckets[self._index(sku)]:
            if row[0] == sku:
                return row
        return None

    def _grow(self):
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]

        # Số ô đã đổi nên phải tính lại chỉ số cho từng mã.
        for bucket in old_buckets:
            for row in bucket:
                self._buckets[self._index(row[0])].append(row)

    def add(self, sku, qty):
        """Nhập kho qty cái; trả tồn mới."""
        row = self._find(sku)
        if row is not None:
            row[1] += qty
            return row[1]

        # Chỉ mở rộng khi thêm mã mới sẽ làm hệ số tải vượt 0,75.
        if self._size + 1 > self._capacity * 0.75:
            self._grow()

        index = self._index(sku)
        self._buckets[index].append([sku, qty])
        self._size += 1
        return qty

    def take(self, sku, qty):
        """Xuất kho qty cái; trả tồn còn lại."""
        row = self._find(sku)
        if row is None:
            raise ValueError(f"Không có mã {sku}")
        if qty > row[1]:
            raise ValueError(f"Không đủ hàng {sku} (còn {row[1]})")

        # Tồn về 0 vẫn giữ mã trong sổ.
        row[1] -= qty
        return row[1]

    def qty(self, sku):
        """Tồn của mã; mã chưa từng nhập thì báo lỗi."""
        row = self._find(sku)
        if row is None:
            raise ValueError(f"Không có mã {sku}")
        return row[1]

    def size(self):
        """Số mã SKU khác nhau."""
        return self._size

    def pairs(self):
        """List (sku, tồn) theo thứ tự bất kỳ."""
        result = []
        for bucket in self._buckets:
            for sku, qty in bucket:
                result.append((sku, qty))
        return result


class Store:
    """Có sẵn. Kho: sổ tồn đang dùng."""

    def __init__(self, stock):
        self.stock = stock


def make_store(cls=StockV1):
    """Có sẵn. Kho mẫu: 6 mã."""
    stock = cls()
    for sku, qty in (("AT-BASIC-M", 120), ("AT-BASIC-L", 80), ("QJ-SHORT-M", 45), ("TAT-COTTON", 300), ("AK-GIO-XL", 12), ("QL-JOG-L", 0)):
        stock.add(sku, qty)
    return Store(stock)


def parse(text):
    """(SKU in hoa, số lượng) từ "SKU xSỐ"; SKU 3 đến 15 ký tự chữ, số, gạch ngang; số lượng 1 đến 10000."""
    text = text.strip()
    message = f"Dòng hàng sai dạng: {text}"
    parts = text.split()
    if len(parts) != 2:
        raise ValueError(message)

    sku, quantity_text = parts
    if not 3 <= len(sku) <= 15:
        raise ValueError(message)
    for char in sku:
        if not char.isalnum() and char != "-":
            raise ValueError(message)

    if not quantity_text.startswith("x") or not quantity_text[1:].isdecimal():
        raise ValueError(message)

    try:
        quantity = int(quantity_text[1:])
    except ValueError:
        raise ValueError(message) from None

    if not 1 <= quantity <= 10000:
        raise ValueError(message)
    return sku.upper(), quantity


def switch(store, cls):
    """Đổi giải pháp, giữ nguyên mọi mã và tồn."""
    new_stock = cls()
    for sku, qty in store.stock.pairs():
        new_stock.add(sku, qty)
    store.stock = new_stock


def workload(cls, n):
    """Có sẵn. Nhập n mã, rồi n lần xuất kho và n lần tra."""
    s = cls()
    for i in range(n):
        s.add("SKU%06d" % i, 5)
    for i in range(n):
        s.take("SKU%06d" % ((i * 7919) % n), 1)
        s.qty("SKU%06d" % ((i * 104729) % n))


def benchmark(sizes):
    """Mỗi n: (n, ms giải pháp 1, ms giải pháp 2) của workload."""
    result = []
    for n in sizes:
        ms_v1 = timeit.timeit(lambda: workload(StockV1, n), number=1) * 1000
        ms_v2 = timeit.timeit(lambda: workload(StockV2, n), number=1) * 1000
        result.append((n, ms_v1, ms_v2))
    return result

