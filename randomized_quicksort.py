
import random

def randomized_quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    left, equal, right = [], [], []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            right.append(x)
    return randomized_quicksort(left) + equal + randomized_quicksort(right)

if __name__ == "__main__":
    print(randomized_quicksort([5,3,8,4,2,7,1,10]))
