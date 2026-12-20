class Catalog:
    def __init__(self, size=11):
        if size < 1:
            raise ValueError("Cədvəl ölçüsü müsbət olmalıdır")
        self.buckets = [[] for _ in range(size)]

    def index(self, isbn):
        code = 0
        for char in isbn:
            code = (37 * code + ord(char)) % len(self.buckets)
        return code

    def add(self, isbn, title):
        chain = self.buckets[self.index(isbn)]
        for i, (key, _) in enumerate(chain):
            if key == isbn:
                chain[i] = (isbn, title)
                return
        chain.append((isbn, title))

    def find(self, isbn):
        for key, title in self.buckets[self.index(isbn)]:
            if key == isbn:
                return title
        return None


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    books = Catalog(3)
    books.add("101", "Ana")
    books.add("104", "Dəli Kür")
    print(books.buckets)
    print(books.find("104"))
