"""Nghiên cứu cách đo thời gian report_fast bằng perf_counter và timeit.repeat."""
import statistics
import time
import timeit

from bao_cao_ca import make_big_orders, report_fast


def main():
    orders = make_big_orders(50000)
    individual_ms = []
    for _ in range(20):
        start = time.perf_counter()
        report_fast(orders, 3)
        individual_ms.append((time.perf_counter() - start) * 1000)

    print("20 lần perf_counter (ms)")
    print(f"Nhỏ nhất: {min(individual_ms):.4f}")
    print(f"Lớn nhất: {max(individual_ms):.4f}")
    print(f"Trung vị: {statistics.median(individual_ms):.4f}")

    repeated_seconds = timeit.repeat(
        stmt="report_fast(orders, 3)",
        globals={"report_fast": report_fast, "orders": orders},
        repeat=5,
        number=10,
    )
    repeated_ms = [elapsed * 1000 / 10 for elapsed in repeated_seconds]
    print("\ntimeit.repeat(repeat=5, number=10), ms/lần gọi")
    print(f"Nhỏ nhất: {min(repeated_ms):.4f}")
    print(f"Lớn nhất: {max(repeated_ms):.4f}")
    print(f"Trung vị: {statistics.median(repeated_ms):.4f}")


if __name__ == "__main__":
    main()
