"""Запустить ApacheBench только на локальных адресах и сохранить измерения."""

import csv
import json
import re
import subprocess
import sys
import time
from urllib.request import urlopen

import matplotlib.pyplot as plt

CASES = [
    ("FastAPI", 8801, "high_cpu_endpoint"),
    ("FastAPI thread", 8801, "high_cpu_endpoint_fixed"),
    ("Flask", 8802, "high_cpu_endpoint"),
    ("Tornado", 8803, "high_cpu_endpoint"),
]


def measure(url: str, concurrency: int) -> list[float]:
    """Проверить контрольную сумму, затем измерить RPS и задержки."""
    with urlopen(url, timeout=10) as response:
        assert json.load(response)["result"] == 49_999_995_000_000
    report = subprocess.check_output(
        ["ab", "-n", "16", "-c", str(concurrency), url], text=True
    )
    fields = [r"Requests per second:", r"\s*50%", r"\s*95%", r"Failed requests:"]
    return [float(re.search(r"^" + key + r"\s+([\d.]+)", report, re.M)[1])
            for key in fields]


def main() -> None:
    """Проверить серверы по очереди и построить графики."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["server", "concurrency", "rps", "p50_ms", "p95_ms", "failed"])
        for label, port, path in CASES:
            server = subprocess.Popen([sys.executable, "servers.py", label.split()[0].lower()])
            try:
                time.sleep(2)
                if server.poll() is not None:
                    raise RuntimeError(label)
                levels = [1, 4, 8]
                rows = []
                for level in levels:
                    row = measure(f"http://127.0.0.1:{port}/{path}", level)
                    rows.append(row)
                    writer.writerow([label, level, *row])
                    file.flush()
                for axis, column in zip(axes, [0, 2]):
                    axis.plot(levels, [r[column] for r in rows], "o-", label=label)
            finally:
                server.terminate()
                server.wait()
    for axis, title in zip(axes, ["Запросов в секунду", "95-й процентиль, мс"]):
        axis.set(title=title, xlabel="Одновременные запросы", xticks=levels, ylim=(0, None))
        axis.grid(alpha=0.25)
        axis.legend()
    fig.savefig("results.png", dpi=150)


if __name__ == "__main__":
    main()
