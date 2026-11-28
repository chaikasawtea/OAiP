import sys

def create_list(n):
    return [x**2 for x in range(n)]

def create_gen(n):
    return (x**2 for x in range(n))

n = 1000000

lst = create_list(n)
gen = create_gen(n)

print(f"Размер списка: {sys.getsizeof(lst)} байт")
print(f"Размер генератора: {sys.getsizeof(gen)} байт")

# Вывод:
# Сложность по памяти у списка — O(n), так как он хранит все n элементов одновременно в оперативной памяти.
# Сложность по памяти у генератора — O(1), так как он хранит только текущее состояние и выдает элементы по одному, не занимая память под весь массив.