import time

lst1 = list(range(100_000))
lst2 = list(range(100_000))

start_time = time.time()
for _ in range(1000):
    lst1.pop(0)
time_pop_zero = time.time() - start_time

start_time = time.time()
for _ in range(1000):
    lst2.pop()
time_pop_end = time.time() - start_time

print(f"Время pop(0): {time_pop_zero:.5f} сек.")
print(f"Время pop():  {time_pop_end:.5f} сек.")

# Вывод:
# Операция pop() (с конца) работает значительно быстрее.
# Сложность pop() с конца — O(1), так как не нужно сдвигать элементы.
# Сложность pop(0) с начала — O(n), так как после удаления первого элемента Python вынужден сдвинуть все оставшиеся элементы на один шаг влево.