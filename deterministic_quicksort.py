
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left, equal, right = [], [], []
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            right.append(x)
    return quicksort(left) + equal + quicksort(right)

if __name__ == "__main__":
    print(quicksort([5,3,8,4,2,7,1,10]))
