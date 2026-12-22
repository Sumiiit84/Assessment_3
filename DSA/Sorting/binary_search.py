def Bubble_Sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


def Binary_Search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1


n = int(input("How Many Elements You want:- "))
count = 1
arr = []
for i in range(n):
    i = int(input(f"Enter a {count} element:- "))
    arr.append(i)
    count += 1

Bubble_Sort(arr)

print("Sorted Array:", arr)

key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")