"""Замеры времени, вызовов правил и статистики кэша для двух вариантов."""

from pathlib import Path
from statistics import mean
from timeit import Timer

import matplotlib.pyplot as plt

from bin_tree import (
    Builder,
    Number,
    Rule,
    TreeNode,
    gen_bin_tree_iterative,
    gen_bin_tree_iterative_memo,
    gen_bin_tree_recursive,
    gen_bin_tree_recursive_lru,
    gen_bin_tree_recursive_memo,
    make_lru,
)

Args = tuple[int, Number, Rule, Rule]
HEIGHTS = range(2, 17, 2)
RULES: dict[int, tuple[Rule, Rule]] = {
    7: (lambda x: x * 3, lambda x: x - 4),
    13: (lambda x: x + 1, lambda x: x - 1),
}
BUILDERS = {
    "Рекурсия": gen_bin_tree_recursive,
    "Цикл": gen_bin_tree_iterative,
    "Цикл с кэшем": gen_bin_tree_iterative_memo,
    "memoize": gen_bin_tree_recursive_memo,
    "lru_cache": gen_bin_tree_recursive_lru,
}
OUT = Path(__file__).parent


def measure_ms(build: Builder, args: Args, warm: bool = False) -> float:
    """Усреднить 5 отдельных вызовов build в мс с очисткой до каждого замера.

    При warm=True заранее заполнить постоянный кэш теми же аргументами.
    Удерживать дерево до конца замера, исключая время его освобождения.
    """
    clear = getattr(build, "cache_clear", None)
    if warm and clear is None:
        raise ValueError("Повторный вызов требует постоянного кэша")
    results: list[TreeNode] = []

    def setup() -> None:
        results.clear()
        if clear:
            clear()
        if warm:
            build(*args)

    def run() -> None:
        results.append(build(*args))

    samples = Timer(run, setup).repeat(repeat=5, number=1)
    if clear:
        clear()
    if build in (gen_bin_tree_iterative, gen_bin_tree_recursive):
        assert max(samples) < 1, "Уменьшите верхнюю границу высоты"
    return mean(samples) * 1000


def count_rules(build: Builder, args: Args) -> int:
    """Проверить равенство счётчиков и вернуть число вызовов одного правила."""
    height, root, left, right = args
    counts = [0, 0]

    def counted(rule: Rule, index: int) -> Rule:
        def apply(value: Number) -> Number:
            counts[index] += 1
            return rule(value)

        return apply

    clear = getattr(build, "cache_clear", None)
    if clear:
        clear()
    build(height, root, counted(left, 0), counted(right, 1))
    if clear:
        clear()
    assert counts[0] == counts[1]
    return counts[0]


def plot(variant: int, warm: bool, series: dict[str, list[float]]) -> str:
    """Построить график средних времён и вернуть имя PNG."""
    fig, ax = plt.subplots(figsize=(9, 4.8), layout="constrained")
    scenario = "Повторный вызов" if warm else "Одно построение"
    for label, times in series.items():
        index = list(BUILDERS).index(label)
        ax.plot(HEIGHTS, times, marker="os^Dx"[index], color=f"C{index}", label=label)
    if not warm:
        ax.set_yscale("log")
    ax.set(
        title=f"Вариант {variant} · {scenario}",
        xlabel="Высота дерева",
        ylabel="Среднее время, мс",
        xticks=list(HEIGHTS),
    )
    ax.grid(alpha=0.25)
    ax.legend()
    filename = f"v{variant}-{'warm' if warm else 'cold'}.png"
    fig.savefig(OUT / filename, dpi=140)
    plt.close(fig)
    return filename


def table(headers: list[str], rows: list[list[str]]) -> str:
    """Сформировать таблицу Markdown."""
    data = [headers, ["---"] * len(headers), *rows]
    return "\n".join("| " + " | ".join(row) + " |" for row in data)


def compare(variant: int) -> list[str]:
    """Измерить оба сценария и проверить число вызовов каждого правила."""
    sections = [f"## Вариант {variant}"]
    args = [(h, variant, *RULES[variant]) for h in HEIGHTS]
    for warm in (False, True):
        series = {
            label: [measure_ms(build, a, warm) for a in args]
            for label, build in BUILDERS.items()
            if not warm or hasattr(build, "cache_clear")
        }
        title = "Повторный вызов" if warm else "Одно построение"
        rows = [
            [str(h), *(f"{v[i]:.6f}" for v in series.values())]
            for i, h in enumerate(HEIGHTS)
        ]
        sections.extend(
            [
                f"### {title}, мс",
                table(["h", *series], rows),
                f"![{title}, вариант {variant}]({plot(variant, warm, series)})",
            ]
        )
    rows = []
    for a in args:
        counts = [count_rules(build, a) for build in BUILDERS.values()]
        assert counts[0] == counts[1] and len(set(counts[2:])) == 1
        gen_bin_tree_recursive_memo(*a)
        gen_bin_tree_recursive_lru(*a)
        info = gen_bin_tree_recursive_lru.cache_info()
        print(variant, a[0], info)
        hits, misses, _, _ = info
        stats = gen_bin_tree_recursive_memo.cache_info()
        assert (stats["hits"], stats["misses"]) == (hits, misses)
        rows.append(list(map(str, [a[0], counts[0], counts[2], hits, misses])))
        gen_bin_tree_recursive_memo.cache_clear()
        gen_bin_tree_recursive_lru.cache_clear()
    sections.extend(
        [
            "### Число вызовов каждого правила и статистика рекурсии",
            table(["h", "Без кэша", "С кэшем", "hits", "misses"], rows),
        ]
    )
    return sections


def limits() -> str:
    """Сравнить размеры кэша для варианта 13 с проверкой равенства деревьев."""
    rows = []
    for h in (2, 4, 6, 8):
        args = (h, 13, *RULES[13])
        for size in (4, 16, None):
            build = make_lru(size)
            elapsed = measure_ms(build, args)
            tree = build(*args)
            hits, misses, _, currsize = build.cache_info()
            assert tree == gen_bin_tree_recursive(*args)
            rows.append(
                [
                    str(h),
                    str(size),
                    str(hits),
                    str(misses),
                    str(currsize),
                    f"{elapsed:.6f}",
                ]
            )
    return table(["h", "maxsize", "hits", "misses", "currsize", "мс"], rows)


if __name__ == "__main__":
    report = [*compare(7), *compare(13), "## Размер LRU-кэша, вариант 13", limits()]
    (OUT / "results.md").write_text("\n\n".join(report) + "\n", encoding="utf-8")
