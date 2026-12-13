class ChainItem:
    def __init__(self, value):
        self.value = value
        self.link = None


class SingleLinkedChain:
    def __init__(self):
        self.first = None

    def prepend(self, value):
        entry = ChainItem(value)
        entry.link = self.first
        self.first = entry
        print(f"Əvvələ əlavə edildi: {value}")

    def append(self, value):
        entry = ChainItem(value)
        if self.first is None:
            self.first = entry
            print(f"Sona əlavə edildi: {value}")
            return
        walker = self.first
        while walker.link is not None:
            walker = walker.link
        walker.link = entry
        print(f"Sona əlavə edildi: {value}")

    def remove_by_value(self, target):
        walker = self.first
        if walker is not None and walker.value == target:
            self.first = walker.link
            print(f"Silinən element: {target}")
            return
        previous = None
        while walker is not None and walker.value != target:
            previous = walker
            walker = walker.link
        if walker is not None:
            previous.link = walker.link
            print(f"Silinən element: {target}")

    def find(self, target):
        walker = self.first
        while walker is not None:
            if walker.value == target:
                print(f"Axtarış nəticəsi — tapıldı: {target}")
                return True
            walker = walker.link
        print(f"Axtarış nəticəsi — tapılmadı: {target}")
        return False

    def invert(self):
        previous = None
        walker = self.first
        while walker is not None:
            following = walker.link
            walker.link = previous
            previous = walker
            walker = following
        self.first = previous
        print("Siyahının sırası tərs çevrildi.")


if __name__ == "__main__":
    chain = SingleLinkedChain()
    chain.append(10)
    chain.append(20)
    chain.prepend(5)
    chain.find(20)
    chain.remove_by_value(10)
    chain.invert()