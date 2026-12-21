def quicksort(arr):
    if len(arr) <= 1:
        return arr
    left = []
    right = []
    pivot = arr[-1]
    for x in arr[:-1]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    return quicksort(left) + [pivot] + quicksort(right)


arr = [5, 3, 8, 4, 2, 7, 1]
print(quicksort(arr))