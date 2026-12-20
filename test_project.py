import os
import subprocess
import sys
import unittest
from pathlib import Path
from shop import Product, insertion_sort, merge_sort, quick_sort, price_range
from portfolio.linkedlist import LinkedList
from portfolio.queue_lab import Bus
from portfolio.catalog import Catalog
from portfolio.bst import insert, contains


def products(prices):
    return [Product(i, str(i), price, 5 - i/10) for i, price in enumerate(prices)]


class ShopTests(unittest.TestCase):
    def check_order(self, prices, expected):
        for method in (insertion_sort, merge_sort, quick_sort):
            with self.subTest(method=method.__name__):
                a = products(prices)
                method(a)
                self.assertEqual([p.price for p in a], expected)
                self.assertCountEqual(a, products(prices))

    def test_empty(self):
        self.check_order([], [])
        self.assertEqual(price_range([], 1, 3), [])

    def test_single(self):
        self.check_order([7], [7])

    def test_ties(self):
        for method in (insertion_sort, merge_sort, quick_sort):
            a = products([25, 25, 8])
            method(a)
            expected = [2, 1, 0] if method == quick_sort else [2, 0, 1]
            self.assertEqual([p.id for p in a], expected)

    def test_zero(self):
        self.check_order([1, 0, 1], [0, 1, 1])

    def test_negative(self):
        with self.assertRaises(ValueError):
            products([-1])

    def test_ascending(self):
        self.check_order([1, 2, 3], [1, 2, 3])

    def test_descending(self):
        self.check_order([3, 2, 1], [1, 2, 3])

    def test_mixed(self):
        self.check_order([4, 7, 1, 3, 4], [1, 3, 4, 4, 7])

    def test_range(self):
        a = products([1, 2, 2, 4, 7])
        self.assertEqual(price_range(a, 2, 4), a[1:4])
        self.assertEqual(price_range(a, 2, 2), a[1:3])
        self.assertEqual(price_range(a, 5, 4), [])
        self.assertEqual(price_range(a, 8, 10), [])


class CommandTests(unittest.TestCase):
    def run_shop(self, low, high):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("shop.py")), str(low), str(high)],
            env=dict(os.environ, PYTHONIOENCODING="cp1252"),
            capture_output=True, encoding="utf-8"
        )

    def test_exact_price(self):
        result = self.run_shop(2500, 2500)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([line.split()[0] for line in result.stdout.splitlines()[1:]],
                         ["Siçan", "Qulaqlıq"])

    def test_no_matches(self):
        result = self.run_shop(801, 2499)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Bu aralıqda məhsul yoxdur.", result.stdout)

    def test_invalid_limits(self):
        for low, high in [(-1, 5), (5, 4)]:
            result = self.run_shop(low, high)
            self.assertEqual(result.returncode, 2)
            self.assertIn("aşağı sərhəd", result.stderr)


class PortfolioTests(unittest.TestCase):
    def test_list(self):
        a = LinkedList()
        a.insert_at_end(3)
        a.insert_at_beginning(1)
        a.reverse()
        self.assertEqual(a.search(3), 0)
        self.assertTrue(a.delete_node(3))
        self.assertEqual(a.search(3), -1)

    def test_bus(self):
        bus = Bus()
        for name, age in [("A", 64), ("B", 65), ("C", 70), ("D", 30)]:
            bus.add(name, age)
        self.assertEqual([bus.take() for _ in range(5)], ["B", "C", "A", "D", None])

    def test_collision(self):
        c = Catalog(3)
        self.assertEqual(c.index("101"), c.index("104"))
        c.add("101", "A")
        c.add("104", "B")
        c.add("101", "C")
        self.assertEqual(c.find("101"), "C")
        self.assertEqual(c.find("104"), "B")
        self.assertIsNone(c.find("107"))

    def test_deep_tree(self):
        root = None
        for key in range(1500):
            root = insert(root, key)
        self.assertTrue(contains(root, 1499))
        self.assertFalse(contains(root, 1500))

    def test_tree(self):
        root = None
        for key in [8, 3, 10, 6, 6]:
            root = insert(root, key)
        self.assertTrue(contains(root, 6))
        self.assertFalse(contains(root, 7))


if __name__ == "__main__":
    unittest.main()
