# Bubble Sort Algorithm

A Python implementation of the Bubble Sort algorithm, a simple sorting algorithm that repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order.

## How It Works

Bubble Sort works by:

1. **Comparing adjacent elements**: Starting from the beginning of the list, it compares each pair of adjacent elements.
2. **Swapping if needed**: If the elements are in the wrong order (the first is greater than the second), they are swapped.
3. **Repeating**: This process is repeated for each element in the list.
4. **Optimization**: After each pass, the largest unsorted element "bubbles up" to its correct position at the end, so we don't need to check it again in subsequent passes.

## Algorithm Steps

- **Outer loop**: Iterates through all elements (n times)
- **Inner loop**: For each iteration, compares adjacent pairs up to `n - i - 1` (where `i` is the current outer loop index)
- **Swap condition**: If `arr[j] > arr[j + 1]`, swap the elements

## Complexity Analysis

### Time Complexity
- **Best Case**: O(n) - when the array is already sorted
- **Average Case**: O(n²) - average number of comparisons
- **Worst Case**: O(n²) - when the array is sorted in reverse order

### Space Complexity
- **O(1)** - Only uses a constant amount of extra memory for temporary variables during swapping

## Usage

Run the script directly:

```bash
python bubble_sort.py
```

### Example Output

```
Original List: [64, 34, 25, 12, 22, 11, 90]
Sorted List: [11, 12, 22, 25, 34, 64, 90]
```

## Custom Usage

You can use the `bubble_sort()` function in your own code:

```python
from bubble_sort import bubble_sort

my_list = [5, 2, 8, 1, 9]
bubble_sort(my_list)
print(my_list)  # Output: [1, 2, 5, 8, 9]
```

**Note**: The function modifies the original list in-place and does not return a new list.

