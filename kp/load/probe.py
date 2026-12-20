"""Измерить отклик короткого маршрута во время параллельного вычисления."""

import csv
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen


def request(path: str) -> float:
    """Измерить полное время локального GET в миллисекундах."""
    start = time.perf_counter()
    with urlopen(f"http://127.0.0.1:8801/{path}", timeout=5) as response:
        response.read()
    return round((time.perf_counter() - start) * 1000, 2)


def main() -> None:
    """Отправлять контрольный GET через 40 мс после старта CPU-запроса."""
    request("")
    with ThreadPoolExecutor(1) as pool, open("probe.csv", "w", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["path", "cpu_ms", "ping_ms"])
        for path in ["high_cpu_endpoint", "high_cpu_endpoint_fixed"] * 5:
            running = pool.submit(request, path)
            time.sleep(0.04)
            ping = request("")
            writer.writerow([path, running.result(), ping])


if __name__ == "__main__":
    main()
