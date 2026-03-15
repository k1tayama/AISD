class BitFlags:
    def __init__(self, N: int, bits: int = 0):
        if not isinstance(N, int) or N <= 0:
            raise ValueError("N должно быть положительным целым числом")
        self.N = N
        self._bits = bits & ((1 << N) - 1)

    def add(self, index: int):
        if not isinstance(index, int) or index < 0 or index >= self.N:
            raise IndexError(f"Индекс должен быть целым числом от 0 до {self.N-1}")
        self._bits |= (1 << index)

    def remove(self, index: int):
        if not isinstance(index, int) or index < 0 or index >= self.N:
            raise IndexError(f"Индекс должен быть целым числом от 0 до {self.N-1}")
        self._bits &= ~(1 << index)

    def contains(self, index: int):
        if not isinstance(index, int) or index < 0 or index >= self.N:
            raise IndexError(f"Индекс должен быть целым числом от 0 до {self.N-1}")
        return (self._bits >> index) & 1 == 1

    def count(self):
        return self._bits.bit_count()

    def clear(self):
        self._bits = 0

    def union(self, other: "BitFlags"):
        new_N = max(self.N, other.N)
        new_bits = self._bits | other._bits
        return BitFlags(new_N, new_bits)

    def intersection(self, other: "BitFlags"):
        new_N = max(self.N, other.N)
        new_bits = self._bits & other._bits
        return BitFlags(new_N, new_bits)

    def __str__(self):
        elements = [i for i in range(self.N) if self.contains(i)]
        return f"BitFlags(N={self.N}): {elements}"

#тесты
def test_add():
    bf = BitFlags(10)
    bf.add(3)
    bf.add(7)
    assert bf.contains(3) == True
    assert bf.contains(7) == True
    assert bf.count() == 2
    print("test_add passed")

def test_remove():
    bf = BitFlags(10)
    bf.add(3)
    bf.add(7)
    bf.remove(3)
    assert bf.contains(3) == False
    assert bf.contains(7) == True
    assert bf.count() == 1
    bf.remove(5)
    assert bf.count() == 1
    print("test_remove passed")


def test_contains():
    bf = BitFlags(10)
    bf.add(5)
    assert bf.contains(5) == True
    assert bf.contains(0) == False
    assert bf.contains(9) == False
    bf.add(0)
    bf.add(9)
    assert bf.contains(0) == True
    assert bf.contains(9) == True
    print("test_contains passed")


def test_count():
    bf = BitFlags(10)
    assert bf.count() == 0
    bf.add(2)
    bf.add(4)
    bf.add(6)
    assert bf.count() == 3
    bf.add(2)  
    assert bf.count() == 3
    print("test_count passed")


def test_clear():
    bf = BitFlags(10)
    bf.add(1)
    bf.add(8)
    assert bf.count() == 2
    bf.clear()
    assert bf.count() == 0
    assert bf.contains(1) == False
    assert bf.contains(8) == False
    print("test_clear passed")


def test_union():
    bf1 = BitFlags(10)
    bf1.add(2)
    bf1.add(5)

    bf2 = BitFlags(10)
    bf2.add(5)
    bf2.add(7)

    bf3 = bf1.union(bf2)
    assert bf3.N == 10
    assert bf3.contains(2) == True
    assert bf3.contains(5) == True
    assert bf3.contains(7) == True
    assert bf3.contains(0) == False
    assert bf3.count() == 3

    bf4 = BitFlags(5)
    bf4.add(3)
    bf4.add(4)
    bf5 = bf1.union(bf4)  
    assert bf5.N == 10
    assert bf5.contains(3) == True
    assert bf5.contains(4) == True
    assert bf5.contains(2) == True
    assert bf5.contains(5) == True
    assert bf5.count() == 4
    print("test_union passed")


def test_intersection():
    bf1 = BitFlags(10)
    bf1.add(2)
    bf1.add(5)
    bf1.add(8)

    bf2 = BitFlags(10)
    bf2.add(5)
    bf2.add(7)
    bf2.add(8)

    bf3 = bf1.intersection(bf2)
    assert bf3.N == 10
    assert bf3.contains(5) == True
    assert bf3.contains(8) == True
    assert bf3.contains(2) == False
    assert bf3.contains(7) == False
    assert bf3.count() == 2

    bf4 = BitFlags(5)
    bf4.add(3)
    bf4.add(4)
    bf5 = bf1.intersection(bf4)   
    assert bf5.N == 10
    assert bf5.count() == 0       
    print("test_intersection passed")


def test_edge_cases():
    bf = BitFlags(5)
    try:
        bf.add(5)
        assert False
    except IndexError:
        pass
    try:
        bf.remove(-1)
        assert False
    except IndexError:
        pass
    try:
        bf.contains(10)
        assert False
    except IndexError:
        pass

    bf.clear()
    assert bf.count() == 0

    bf1 = BitFlags(8)
    bf1.add(2)
    bf2 = BitFlags(8)
    bf3 = bf1.union(bf2)
    assert bf3.count() == 1
    assert bf3.contains(2)

    bf4 = bf1.intersection(bf2)
    assert bf4.count() == 0

    print("test_edge_cases passed")



def main():
    print("Демонстрация работы BitFlags:\n")

    bf = BitFlags(10)
    print("Исходное множество:", bf)

    bf.add(3)
    bf.add(7)
    print("После add(3), add(7):", bf)

    print("contains(3):", bf.contains(3))
    print("contains(4):", bf.contains(4))

    bf.remove(3)
    print("После remove(3):", bf)
    print("contains(3):", bf.contains(3))

    print("count():", bf.count())

    bf.clear()
    print("После clear():", bf)
    print("count():", bf.count())

    bf1 = BitFlags(10)
    bf1.add(2)
    bf1.add(5)
    bf1.add(8)

    bf2 = BitFlags(10)
    bf2.add(5)
    bf2.add(7)
    bf2.add(9)

    print("\nbf1:", bf1)
    print("bf2:", bf2)

    bf_union = bf1.union(bf2)
    print("bf1 union bf2:", bf_union)

    bf_intersection = bf1.intersection(bf2)
    print("bf1 intersection bf2:", bf_intersection)

    bf3 = BitFlags(5)
    bf3.add(3)
    bf3.add(4)
    print("\nbf3 (N=5):", bf3)
    bf_union2 = bf1.union(bf3)
    print("bf1 (N=10) union bf3 (N=5):", bf_union2)
    bf_intersection2 = bf1.intersection(bf3)
    print("bf1 (N=10) intersection bf3 (N=5):", bf_intersection2)

    print("\n" + "="*40)
    print("Запуск тестов:")
    print("="*40)
    test_add()
    test_remove()
    test_contains()
    test_count()
    test_clear()
    test_union()
    test_intersection()
    test_edge_cases()
    print("\nВсе тесты пройдены успешно!")


if __name__ == "__main__":
    main()