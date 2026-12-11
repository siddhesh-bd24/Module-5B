# NumPy Program: Column-wise Sorting of a 2D Array

## 🎯 Aim
To write a **NumPy** program that sorts the elements in each column of a given 2D array in ascending order.

## 🧠 Algorithm

1. **Import NumPy**: Start by importing the NumPy library.
2. **Get Input**: Accept a 2D NumPy array from the user.
3. **Sort Column-wise**: Use the `np.sort()` function with `axis=0` to sort each column in ascending order.
4. **Store Result**: Store the sorted result in a new array.
5. **Display Output**: Print the original array and the column-wise sorted array.

## 🧾 Program

**Source File:** [Question-1.py](Question-1.py)

```python
import numpy as np

rows = int(input("Enter number of rows: "))
print("Enter each row with space-separated integers:")
data = [list(map(int, input(f"Row {i + 1}: ").split())) for i in range(rows)]

arr = np.array(data)
sorted_arr = np.sort(arr, axis=0)

print("Original Array:")
print(arr)
print("Column-wise Sorted Array:")
print(sorted_arr)
```

## Output

![Program Output](images/Question-1.png)

## Result

Thus, the NumPy program to perform column-wise sorting of a 2D array using `np.sort(..., axis=0)` was executed successfully and the output was verified.
