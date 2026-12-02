"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng TGDĐ Quận 7."""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def _normalize_code(code):
    """Chuẩn hóa mã nhân viên dùng chung cho các thao tác."""
    return code.strip().upper()


def find_staff(staff, code):
    """Nhân viên có mã code (không phân biệt hoa thường, bỏ khoảng trắng) hoặc None."""
    normalized_code = _normalize_code(code)
    for employee in staff:
        if employee[0] == normalized_code:
            return employee
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới cho nhân viên, trả về nhân viên đó."""
    normalized_code = _normalize_code(code)
    employee = find_staff(staff, normalized_code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {normalized_code}")
    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    employee[2] += amount
    return employee


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa."""
    employee = find_staff(staff, code)
    if employee is None:
        raise ValueError(f"Không có nhân viên {_normalize_code(code)}")
    staff.remove(employee)
    return employee


def ranking(staff):
    """Trả về bảng mới xếp doanh số giảm dần, không đổi bảng gốc."""
    return sorted(staff, key=lambda employee: employee[2], reverse=True)


def best_and_worst(staff):
    """Tìm đồng thời cao nhất và thấp nhất trong một lượt duyệt; bảng rỗng trả None."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]
    for employee in staff[1:]:
        # Chỉ dùng dấu lớn/nhỏ để khi bằng nhau giữ người đứng trước.
        if employee[2] > best[2]:
            best = employee
        if employee[2] < worst[2]:
            worst = employee
    return best, worst


def count_kpi(staff, threshold_text):
    """Đếm số nhân viên có doanh số >= ngưỡng KPI."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for employee in staff:
        if employee[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Trả về doanh số trung bình hoặc None khi bảng rỗng."""
    if not staff:
        return None
    total = 0
    for employee in staff:
        total += employee[2]
    return total / len(staff)
