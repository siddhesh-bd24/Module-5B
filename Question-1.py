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
