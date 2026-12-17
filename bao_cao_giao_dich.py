"""Báo cáo khách hàng giao dịch nhiều lần trong ngày cho VPBank: bản cũ chậm và bản mới."""
import re
import timeit


def make_transactions():
    """Có sẵn. Giao dịch mẫu: (mã khách, số tiền)."""
    return [("KH01", 500000), ("KH02", 120000), ("kh01 ", 300000), ("KH03", 0), ("KH02", 80000),
            ("KH01", 200000), ("KH04", 1000000), ("KH03", 50000), ("KH02", -5000), ("KH02", 70000)]


def report_slow(transactions, k):
    """Có sẵn. Bản cũ: (khách, số giao dịch hợp lệ, tổng tiền) của khách có ít nhất k giao dịch hợp lệ (số tiền > 0),
    theo thứ tự khách xuất hiện lần đầu (kể cả lần đầu là giao dịch lỗi). Ngưỡng sai báo ValueError."""
    if not isinstance(k, int) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")
    customers = []
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in customers:
            customers.append(code)
    result = []
    for code in customers:
        count = total = 0
        for customer, amount in transactions:
            if customer.strip().upper() == code and amount > 0:
                count += 1
                total += amount
        if count >= k:
            result.append((code, count, total))
    return result


def report_fast(transactions, k):
    """Bản mới: cùng kết quả, cùng lỗi với report_slow, một lượt qua dữ liệu."""
    if not isinstance(k, int) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")

    order = []
    totals = {}
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in totals:
            totals[code] = [0, 0]
            order.append(code)
        if amount > 0:
            totals[code][0] += 1
            totals[code][1] += amount

    result = []
    for code in order:
        count, total = totals[code]
        if count >= k:
            result.append((code, count, total))
    return result


def add_transaction(transactions, customer_text, amount_text):
    """Thêm giao dịch nhập tay; trả mã khách đã chuẩn hóa."""
    code = customer_text.strip().upper()
    if not re.fullmatch(r"KH\d{2,6}", code):
        raise ValueError("Mã khách phải là KH và 2 đến 6 chữ số")

    try:
        amount = int(amount_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương") from None
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    transactions.append((code, amount))
    return code


def parse_k(text):
    """Ngưỡng từ chuỗi nhập."""
    try:
        k = int(text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên") from None
    if k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")
    return k


def workload(n):
    """Có sẵn. n giao dịch của n // 4 khách."""
    return [("KH%05d" % (i % (n // 4)), 1000 + i % 7) for i in range(n)]


def benchmark(sizes):
    """Mỗi n: (n, ms bản cũ, ms bản mới) với k = 3."""
    rows = []
    for n in sizes:
        data = workload(n)
        old_ms = timeit.timeit(lambda: report_slow(data, 3), number=1) * 1000
        new_ms = timeit.timeit(lambda: report_fast(data, 3), number=1) * 1000
        rows.append((n, old_ms, new_ms))
    return rows
