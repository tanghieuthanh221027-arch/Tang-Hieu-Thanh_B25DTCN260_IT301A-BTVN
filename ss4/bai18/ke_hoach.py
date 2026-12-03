"""Lập kế hoạch tiết kiệm góp tăng dần cho tính năng "Heo đất" của ví MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    """List các bộ (tháng, số dư cuối tháng) từ tháng 1 tới tháng đầu tiên số dư đạt goal; mức góp tăng step sau mỗi tháng; đã đủ thì []; quá 600 tháng thì None.

    Ý tưởng: vòng lặp theo tháng, tối đa LIMIT_MONTHS lần. Tháng nào mức góp không dương
    thì không góp (số dư giữ nguyên) nhưng vẫn tính là một tháng.
    Độ phức tạp: thời gian O(m), bộ nhớ O(m) cho list kết quả, m <= 600; không dùng call stack.
    """
    schedule = []
    contribution = monthly
    for month in range(1, LIMIT_MONTHS + 1):
        if balance >= goal:
            return schedule
        if contribution > 0:
            balance += contribution
        schedule.append((month, balance))
        contribution += step
    return schedule if balance >= goal else None


def months_needed(balance, goal, monthly, step):
    """Số tháng cần góp; đã đủ thì 0; không đạt trong 600 tháng thì None.

    Ý tưởng: dùng lại savings_schedule, số tháng chính là độ dài lịch.
    Độ phức tạp: thời gian O(m), bộ nhớ O(m) (do lịch), m <= 600.
    """
    schedule = savings_schedule(balance, goal, monthly, step)
    if schedule is None:
        return None
    return len(schedule)


def plan_message(balance, goal, monthly, step):
    """Thông báo trên màn hình Heo đất.

    Ý tưởng: kiểm tra dữ liệu, rồi dùng lại savings_schedule để lấy tháng cuối.
    Độ phức tạp: thời gian O(m), bộ nhớ O(m), m <= 600.
    """
    if goal <= 0 or balance < 0:
        return "Dữ liệu không hợp lệ."
    schedule = savings_schedule(balance, goal, monthly, step)
    if schedule is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."
    if not schedule:
        return "Đã đủ mục tiêu."
    months = len(schedule)
    last_contribution = monthly + (months - 1) * step
    final_balance = schedule[-1][1]
    return (f"Cần {months} tháng, tháng cuối góp {money(last_contribution)}đ, "
            f"số dư {money(final_balance)}đ.")


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))