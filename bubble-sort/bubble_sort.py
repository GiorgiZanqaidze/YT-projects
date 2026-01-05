def bubble_sort(arr):
    # Get the length of the list
    n = len(arr)

    # Traverse through all elements in the list
    for i in range(n):

        # Last i elements are already in place, so we don't check them
        for j in range(0, n - i - 1):

            # Traverse the list from 0 to n-i-1
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# --- Test the code ---

# Create a sample list
my_list = [64, 34, 25, 12, 22, 11, 90]

print("Original List:", my_list)

# Run the sort function
bubble_sort(my_list)

print("Sorted List:", my_list)

