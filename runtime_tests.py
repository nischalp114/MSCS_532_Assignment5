
import time, random
from deterministic_quicksort import quicksort
from randomized_quicksort import randomized_quicksort

def run_test(func, arr):
    start = time.time()
    func(arr.copy())
    return time.time() - start

sizes = [1000, 10000, 50000]

for n in sizes:
    data_random = [random.randint(0, 100000) for _ in range(n)]
    data_sorted = sorted(data_random)
    data_reverse = list(reversed(data_sorted))

    print(f"\nArray size = {n}")
    print("Deterministic on random:", run_test(quicksort, data_random))
    print("Randomized on random:", run_test(randomized_quicksort, data_random))
    print("Deterministic on sorted:", run_test(quicksort, data_sorted))
    print("Randomized on sorted:", run_test(randomized_quicksort, data_sorted))
    print("Deterministic on reverse:", run_test(quicksort, data_reverse))
    print("Randomized on reverse:", run_test(randomized_quicksort, data_reverse))
