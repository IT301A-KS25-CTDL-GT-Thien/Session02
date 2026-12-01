"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total = 0
    for order in orders:
        total += order[3]
    return len(orders), total


def find_order(orders, code):
    """Tìm đơn theo mã và trả về (đơn hoặc None, số lần so sánh)."""
    code = code.strip().upper()
    steps = 0
    for order in orders:
        steps += 1
        if order[0] == code:
            return order, steps
    return None, steps


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn hợp lệ vào cuối danh sách; dữ liệu sai báo ValueError."""
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()
    if not code:
        raise ValueError("Mã đơn không được để trống")
    order, steps = find_order(orders, code)
    if order is not None:
        raise ValueError(f"Mã đơn {code} đã tồn tại")
    if not name:
        raise ValueError("Người nhận không được để trống")
    if not district:
        raise ValueError("Quận không được để trống")
    try:
        cod = int(cod_text)
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if cod < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    # Chỉ thêm sau khi tất cả dữ liệu đã hợp lệ.
    new_order = [code, name, district, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Đếm số đơn theo quận, không phân biệt hoa thường."""
    district = district.strip().lower()
    count = 0
    for order in orders:
        if order[2].strip().lower() == district:
            count += 1
    return count
