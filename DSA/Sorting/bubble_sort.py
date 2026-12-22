def Bubble_Sort(arr):
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j] > arr[j+1]:
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp

    return arr


n = int(input("How Many Elements You want:- "))
count = 1
arr = []
for i in range(n):
    i = int(input(f"Enter a {count} element:- "))
    arr.append(i)
    count += 1
print("\n Bubble Sort:- ", Bubble_Sort(arr))