array = [12, 2121, 43, 54, 45, 3]


def bubble_sort(arr):

    n = len(arr)


    for i in range(n):

        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

bubble_sort(array)

print(array)