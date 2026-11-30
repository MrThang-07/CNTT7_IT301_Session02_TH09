"""Chương trình menu dòng lệnh sổ đơn The Coffee House. Chạy: python main.py"""
from bao_cao_ca import DRINKS, make_orders, report_fast, add_order, find_order, benchmark

SIZES = (5000, 10000, 20000)


def show_menu():
    """In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    """Hiển thị thực đơn, nhận dữ liệu và ghi đơn mới."""
    for index, drink in enumerate(DRINKS, start=1):
        print(f"{index}. {drink}")
    drink_text = input("Chọn món: ")
    cups_text = input("Số ly: ")
    try:
        order = add_order(orders, drink_text, cups_text)
        print(f"Đã ghi {order[0]}: {order[2]} ly {order[1]}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(orders):
    """In báo cáo cuối ca bằng phiên bản tối ưu."""
    total, drink_count, best, best_cups, recent = report_fast(orders, 3)
    if not orders:
        print("Ca này chưa có đơn nào.")
        return
    print(f"Tổng: {total} ly, {drink_count} món.")
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")
    print(f"3 đơn gần nhất: {', '.join(recent)}")


def benchmark_menu():
    """In bảng so sánh thời gian bản cũ và bản mới."""
    print("n | bản cũ (ms) | bản mới (ms)")
    for size, slow_ms, fast_ms in benchmark(SIZES):
        print(f"{size} | {slow_ms:.2f} | {fast_ms:.2f}")


def main():
    """Lặp menu đến khi người dùng chọn thoát."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            add_menu(orders)
        elif choice == "2":
            report_menu(orders)
        elif choice == "3":
            code = input("Nhập mã đơn cần tìm: ")
            order = find_order(orders, code)
            if order is None:
                print("Không tìm thấy đơn.")
            else:
                print(f"{order[0]}: {order[2]} ly {order[1]}.")
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã chốt ca. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
