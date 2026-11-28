import time
import random

def find_pair_fast(arr, target):
    seen = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            return (complement, num)
        seen.add(num)
    return None

arr = [random.randint(1, 10000) for _ in range(10000)]
target = arr[0] + arr[1]

start = time.time()
res = find_pair_fast(arr, target)
print(f"Результат: {res}, время: {time.time() - start:.6f} сек.")