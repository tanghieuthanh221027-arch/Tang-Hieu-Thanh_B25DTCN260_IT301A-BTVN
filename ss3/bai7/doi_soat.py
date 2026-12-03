"""Nghiệp vụ đối soát giao dịch cuối ngày giữa hệ thống cổng thanh toán VNPAY và sao kê ngân hàng.

Mỗi giao dịch là một list: [mã giao dịch, số tiền (đồng)]. Trong mỗi sổ, mã không trùng nhau;
thứ tự trong sổ là thứ tự ghi nhận, không xếp theo mã.
"""
import timeit

SAMPLE_SYSTEM = [["VP1001", 150000], ["VP1002", 2300000], ["VP1003", 89000], ["VP1005", 560000], ["VP1006", 1200000]]
SAMPLE_BANK = [["VP1006", 1200000], ["VP1001", 150000], ["VP1003", 98000], ["VP1004", 45000], ["VP1002", 2300000]]

DIGITS = "0123456789"


def make_books():
    """Có sẵn. Trả về (bản sao sổ hệ thống, bản sao sao kê ngân hàng)."""
    return [tx[:] for tx in SAMPLE_SYSTEM], [tx[:] for tx in SAMPLE_BANK]


def make_big_books(n):
    """Có sẵn. Hai sổ giả lập khoảng n giao dịch, có vài giao dịch thiếu và lệch tiền, thứ tự xáo trộn."""
    system = [[f"VP{(k * 7919) % (n + 17):07d}", 10000 + k] for k in range(n)]
    bank = [[code, amount + (1 if k % 97 == 0 else 0)] for k, (code, amount) in enumerate(system) if k % 50]
    bank.reverse()
    return system, bank


def money(amount):
    """Có sẵn. 2300000 -> "2.300.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_tx(book, code_text, amount_text):
    """Thêm giao dịch vào cuối sổ, trả về giao dịch. Lỗi (sổ giữ nguyên):
    "Mã giao dịch phải gồm VP và 4 chữ số trở lên", "Mã <MÃ> đã có trong sổ", "Số tiền phải là số nguyên dương"."""
    code = code_text.strip().upper()
    digits_part = code[2:]

    if not (code.startswith("VP") and len(digits_part) >= 4 and all(ch in DIGITS for ch in digits_part)):
        raise ValueError("Mã giao dịch phải gồm VP và 4 chữ số trở lên")
    
    for tx in book:
        if tx[0] == code:
            raise ValueError(f"Mã {code} đã có trong sổ")

    amount_clean = amount_text.strip()
    if amount_clean == "" or not all(ch in DIGITS for ch in amount_clean) or int(amount_clean) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    tx = [code, int(amount_clean)]
    book.append(tx)
    return tx


def summary(book):
    """(số giao dịch, tổng tiền)."""
    total = 0
    for tx in book:
        total += tx[1]
    return len(book), total


def reconcile_v1(system, bank):
    """Giải pháp 1. Trả về bộ (mã chỉ có ở hệ thống, mã chỉ có ở ngân hàng, list bộ (mã, tiền hệ thống, tiền ngân hàng)
    của các giao dịch lệch tiền); ba list đều xếp tăng dần theo mã; không làm đổi system, bank."""
    only_system = []
    only_bank = []
    mismatched = []

    for code, amount in system:
        found = False
        for bank_code, bank_amount in bank:
            if bank_code == code:
                found = True
                if bank_amount != amount:
                    mismatched.append((code, amount, bank_amount))
                break
        if not found:
            only_system.append(code)

    for bank_code, _ in bank:
        found = False
        for code, _ in system:
            if code == bank_code:
                found = True
                break
        if not found:
            only_bank.append(bank_code)
    return sorted(only_system), sorted(only_bank), sorted(mismatched)


def reconcile_v2(system, bank):
    """Giải pháp 2: cùng đầu ra với reconcile_v1, cách làm khác và nhanh hơn rõ rệt khi sổ lớn."""
    sorted_system = sorted(system, key=lambda tx: tx[0])
    sorted_bank = sorted(bank, key=lambda tx: tx[0])
    only_system = []
    only_bank = []
    mismatched = []
    i = 0
    j = 0
    while i < len(sorted_system) and j < len(sorted_bank):
        sys_code, sys_amount = sorted_system[i]
        bank_code, bank_amount = sorted_bank[j]
        if sys_code == bank_code:
            if sys_amount != bank_amount:
                mismatched.append((sys_code, sys_amount, bank_amount))
            i += 1
            j += 1
        elif sys_code < bank_code:
            only_system.append(sys_code)
            i += 1
        else:
            only_bank.append(bank_code)
            j += 1
            
    while i < len(sorted_system):
        only_system.append(sorted_system[i][0])
        i += 1
    while j < len(sorted_bank):
        only_bank.append(sorted_bank[j][0])
        j += 1
    return only_system, only_bank, mismatched


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_books(n): đo bằng timeit thời gian một lần reconcile_v1 và reconcile_v2 (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        system, bank = make_big_books(n)
        ms_v1 = timeit.timeit(lambda: reconcile_v1(system, bank), number=number) / number * 1000
        ms_v2 = timeit.timeit(lambda: reconcile_v2(system, bank), number=number) / number * 1000
        rows.append((n, ms_v1, ms_v2))
    return rows
