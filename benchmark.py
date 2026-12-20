import csv
import platform
from random import Random
from time import perf_counter_ns
from pathlib import Path
from shop import Product, insertion_sort, merge_sort, quick_sort


def measure():
    rng = Random(25)
    folder = Path(__file__).parent / "results"
    folder.mkdir(exist_ok=True)
    print(platform.python_version(), platform.platform())
    with (folder / "times.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["order", "n", "method", "run1_ms", "run2_ms",
                         "run3_ms", "mean_ms", "stable_runs"])
        for n in (100, 1000, 5000, 10000):
            prices = [rng.randrange(n // 5) for _ in range(n)]
            for order, values in [("random", prices), ("ascending", [i // 5 for i in range(n)]),
                                  ("descending", [(n-1-i) // 5 for i in range(n)])]:
                data = [Product(i, f"M{i}", x, 5 - 4*i/n) for i, x in enumerate(values)]
                for method in (insertion_sort, merge_sort, quick_sort):
                    times = []
                    stable = 0
                    for _ in range(3):
                        a = data.copy()
                        start = perf_counter_ns()
                        method(a)
                        times.append((perf_counter_ns() - start) / 1_000_000)
                        assert len({p.id for p in a}) == n
                        assert all(x.price <= y.price for x, y in zip(a, a[1:]))
                        stable += all(x.price != y.price or x.id < y.id for x, y in zip(a, a[1:]))
                    writer.writerow([order, n, method.__name__, *times,
                                     round(sum(times) / 3, 6), stable])
                    f.flush()


if __name__ == "__main__":
    measure()
