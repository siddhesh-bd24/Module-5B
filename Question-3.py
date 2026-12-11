import numpy as np

rows = int(input("Enter number of rows: "))
print("Enter each row with space-separated integers:")
data = [list(map(int, input(f"Row {i + 1}: ").split())) for i in range(rows)]
arr = np.array(data)

new_col = list(map(int, input("Enter new second column values (space-separated): ").split()))

arr_deleted = np.delete(arr, 1, axis=1)
arr_updated = np.insert(arr_deleted, 1, new_col, axis=1)

print("Original Array:")
print(arr)
print("Updated Array (Second Column Replaced):")
print(arr_updated)
