def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    for x in left[i:]:
        result.append(x)
    for x in right[j:]:
        result.append(x)
    return result
n = int(input("How Many Elements You want:- "))
count = 1
arr = []
for i in range(n):
    i = int(input(f"Enter a {count} element:- "))
    arr.append(i)
    count += 1
print("\n Merge Sort :- ")
print(merge_sort(arr))