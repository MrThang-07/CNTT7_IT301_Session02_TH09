"""Nghiệp vụ sổ đơn trong ca và báo cáo cuối ca của cửa hàng The Coffee House Hồ Con Rùa.

Mỗi đơn là một list: [mã đơn, tên món, số ly]. Sổ xếp theo thời gian, cũ trước mới sau.
"""
import timeit

DRINKS = ["Cà phê sữa đá", "Trà đào cam sả", "Bạc xỉu", "Trà sữa oolong", "Cold brew"]
SAMPLE_ORDERS = [
    ["TCH0001", "Bạc xỉu", 2], ["TCH0002", "Trà đào cam sả", 1], ["TCH0003", "Cà phê sữa đá", 3],
    ["TCH0004", "Bạc xỉu", 1], ["TCH0005", "Trà đào cam sả", 3], ["TCH0006", "Cold brew", 1],
]


def make_orders():
    """Có sẵn. Trả về bản sao sổ đơn mẫu."""
    return [o[:] for o in SAMPLE_ORDERS]


def make_big_orders(n):
    """Có sẵn. Sổ giả lập n đơn với 30 món khác nhau."""
    return [[f"TCH{k + 1:04d}", f"Món {(k * 7) % 30}", 1 + k % 4] for k in range(n)]


def report_slow(orders, top):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về bộ (tổng số ly, số món khác nhau, món bán nhiều ly nhất
    (bằng nhau lấy món xuất hiện trước trong sổ; sổ rỗng là None), số ly của món đó, list mã của top đơn gần nhất, mới nhất trước)."""
    drinks = []
    for order in orders:
        if order[1] not in drinks:
            drinks = drinks + [order[1]]
    best, best_cups = None, 0
    for drink in drinks:
        cups = 0
        for order in orders:
            if order[1] == drink:
                cups += order[2]
        if cups > best_cups:
            best, best_cups = drink, cups
    total = 0
    for order in orders:
        total += order[2]
    recent = []
    for order in orders:
        recent.insert(0, order[0])
    while len(recent) > top:
        recent.pop()
    return total, len(drinks), best, best_cups, recent


def report_fast(orders, top):
    """Tính báo cáo trong một lượt duyệt, không làm thay đổi sổ đơn."""
    drinks = []
    cup_counts = []
    total = 0

    # Lưu tên món theo thứ tự xuất hiện đầu tiên và cộng dồn số ly.
    for order in orders:
        drink = order[1]
        cups = order[2]
        total += cups
        if drink in drinks:
            drink_index = drinks.index(drink)
            cup_counts[drink_index] += cups
        else:
            drinks.append(drink)
            cup_counts.append(cups)

    # Chỉ cập nhật khi số ly lớn hơn để giữ món xuất hiện trước nếu hòa.
    best = None
    best_cups = 0
    for index in range(len(drinks)):
        if cup_counts[index] > best_cups:
            best = drinks[index]
            best_cups = cup_counts[index]

    # Cắt top đơn cuối sổ và duyệt ngược để đơn mới nhất đứng trước.
    if top <= 0:
        recent = []
    else:
        recent = [order[0] for order in reversed(orders[-top:])]
    return total, len(drinks), best, best_cups, recent


def next_code(orders):
    """Tạo mã đơn tiếp theo dựa trên số đơn hiện có."""
    return f"TCH{len(orders) + 1:04d}"


def add_order(orders, drink_text, cups_text):
    """Kiểm tra dữ liệu, thêm đơn hợp lệ vào cuối sổ và trả về đơn mới."""
    try:
        drink_number = int(drink_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Món phải là số từ 1 đến 5")
    if not 1 <= drink_number <= len(DRINKS):
        raise ValueError("Món phải là số từ 1 đến 5")

    try:
        cups = int(cups_text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")
    if not 1 <= cups <= 20:
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")

    order = [next_code(orders), DRINKS[drink_number - 1], cups]
    orders.append(order)
    return order


def find_order(orders, code):
    """Tìm đơn theo mã, không phân biệt chữ hoa và chữ thường."""
    normalized_code = code.strip().upper()
    for order in orders:
        if order[0].upper() == normalized_code:
            return order
    return None


def benchmark(sizes, number=1):
    """Đo thời gian hai phiên bản trên dữ liệu giả lập; kết quả tính bằng mili giây."""
    rows = []
    for size in sizes:
        orders = make_big_orders(size)
        slow_ms = timeit.timeit(lambda: report_slow(orders, 3), number=number) * 1000
        fast_ms = timeit.timeit(lambda: report_fast(orders, 3), number=number) * 1000
        rows.append((size, slow_ms, fast_ms))
    return rows
