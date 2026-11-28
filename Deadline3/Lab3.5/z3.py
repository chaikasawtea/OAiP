import random
import time

def find_duplicates(arr):
    duplicates = set()
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                duplicates.add(arr[i])
    return duplicates

arr_5000 = [random.randint(1, 10000) for _ in range(5000)]

start = time.time()
find_duplicates(arr_5000)
time_5000 = time.time() - start
print(f"Время для 5000 элементов: {time_5000:.4f} сек.")

arr_10000 = [random.randint(1, 10000) for _ in range(10000)]

start = time.time()
find_duplicates(arr_10000)
time_10000 = time.time() - start
print(f"Время для 10000 элементов: {time_10000:.4f} сек.")

print("\nОтвет: Время выросло примерно в 4 раза.")