from dataclasses import dataclass


@dataclass
class Product:
    id: int
    name: str
    price: int  # qəpiklə
    rating: float

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("Qiymət mənfi ola bilməz")


def insertion_sort(a):
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        # Bərabər qiymətli məhsulu sürüşdürmürük.
        while j >= 0 and a[j].price > item.price:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item


def merge_sort(a):
    if len(a) < 2:
        return
    mid = len(a) // 2
    left, right = a[:mid], a[mid:]
    merge_sort(left)
    merge_sort(right)
    i = j = 0
    for k in range(len(a)):
        # Qiymətlər bərabərdirsə, soldakı məhsul əvvəl gəlir.
        if j == len(right) or (i < len(left) and left[i].price <= right[j].price):
            a[k] = left[i]
            i += 1
        else:
            a[k] = right[j]
            j += 1


def quick_sort(a):
    def divide(lo, hi):
        while lo < hi:
            i, j = lo, hi
            pivot = a[(lo + hi) // 2].price
            while i <= j:
                while a[i].price < pivot:
                    i += 1
                while a[j].price > pivot:
                    j -= 1
                if i <= j:
                    a[i], a[j] = a[j], a[i]
                    i += 1
                    j -= 1
            # Yalnız kiçik hissə üçün yeni çağırış açılır.
            if j - lo < hi - i:
                divide(lo, j)
                lo = i
            else:
                divide(i, hi)
                hi = j

    divide(0, len(a) - 1)


def lower_bound(a, price):
    """İlk uyğun indeksi qaytarır. Bütün qiymətlər kiçikdirsə, nəticə len(a) olur."""
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid].price < price:
            lo = mid + 1
        else:
            hi = mid
    return lo


def price_range(a, low, high):
    """Qiymətə görə artan siyahıda hər iki sərhəd daxildir."""
    i = lower_bound(a, low)
    result = []
    while i < len(a) and a[i].price <= high:
        result.append(a[i])
        i += 1
    return result


if __name__ == "__main__":
    import argparse
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Qiymət aralığı (qəpiklə)")
    parser.add_argument("low", type=int, nargs="?", default=800)
    parser.add_argument("high", type=int, nargs="?", default=2500)
    args = parser.parse_args()
    if args.low < 0 or args.low > args.high:
        parser.error("0 ≤ aşağı sərhəd ≤ yuxarı sərhəd olmalıdır")

    products = [Product(1, "Siçan", 2500, 4.9),
                Product(2, "Qulaqlıq", 2500, 4.6),
                Product(3, "Kabel", 800, 4.3),
                Product(4, "Klaviatura", 4900, 4.1)]
    merge_sort(products)
    print(f"{args.low / 100:g}–{args.high / 100:g} AZN aralığı")
    matches = price_range(products, args.low, args.high)
    if not matches:
        print("Bu aralıqda məhsul yoxdur.")
    for p in matches:
        print(f"{p.name:12} {p.price / 100:.2f} AZN   {p.rating}")
