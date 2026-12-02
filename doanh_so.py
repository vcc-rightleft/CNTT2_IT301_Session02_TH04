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


def find_staff(staff, code):
    code = code.strip().upper()

    # Tìm kiếm tuần tự O(n)
    for employee in staff:
        if employee[0] == code:
            return employee

    return None


def add_sales(staff, code, amount_text):
    code = code.strip().upper()

    employee = find_staff(staff, code)

    if employee is None:
        raise ValueError(
            f"Không có nhân viên {code}"
        )

    amount = parse_positive(
        amount_text,
        "Doanh số phải là số nguyên dương"
    )

    # Chỉ cập nhật sau khi kiểm tra hợp lệ
    employee[2] += amount

    return employee


def remove_staff(staff, code):
    code = code.strip().upper()

    # Tìm kiếm và xóa nhân viên: O(n)
    for i, employee in enumerate(staff):
        if employee[0] == code:
            return staff.pop(i)

    raise ValueError(
        f"Không có nhân viên {code}"
    )


def ranking(staff):
    # Tạo list mới, không thay đổi bảng gốc
    # Thời gian O(n log n), bộ nhớ O(n)
    return sorted(
        staff,
        key=lambda employee: employee[2],
        reverse=True
    )


def best_and_worst(staff):
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]

    # Một vòng lặp: O(n), bộ nhớ phụ O(1)
    for employee in staff:
        if employee[2] > best[2]:
            best = employee

        if employee[2] < worst[2]:
            worst = employee

    return best, worst


def count_kpi(staff, threshold_text):
    threshold = parse_positive(
        threshold_text,
        "Ngưỡng KPI phải là số nguyên dương"
    )

    count = 0

    # Duyệt toàn bộ bảng: O(n)
    for employee in staff:
        if employee[2] >= threshold:
            count += 1

    return count


def average_sales(staff):
    if not staff:
        return None

    total = 0

    # Chỉ dùng biến cộng dồn: bộ nhớ O(1)
    for employee in staff:
        total += employee[2]

    return total / len(staff)