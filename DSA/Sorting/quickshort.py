def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = []
    right = []

    for i in arr[1:]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)

n = int(input("How Many Elements You want:- "))
count = 1
arr = []
for i in range(n):
    i = int(input(f"Enter a {count} element:- "))
    arr.append(i)
    count += 1

result = quick_sort(arr)

print("Quick Sorted Array:", result)