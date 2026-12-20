class Queue:
    def __init__(self):
        self.items = []

    def add(self, name):
        self.items.append(name)

    def take(self):
        if self.items:
            return self.items.pop(0)
        return None


class Bus:
    def __init__(self):
        self.regular = Queue()
        self.priority = Queue()

    def add(self, name, age):
        if age >= 65:
            self.priority.add(name)
        else:
            self.regular.add(name)

    def take(self):
        if self.priority.items:
            return self.priority.take()
        return self.regular.take()


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    bus = Bus()
    bus.add("Aydın", 20)
    bus.add("Sona", 65)
    bus.add("Əli", 69)
    for _ in range(3):
        print(bus.take())
