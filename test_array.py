#Array Properties#
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)   # (2, 3)  -> 2 rows, 3 columns
print(arr.ndim)    # 2       -> 2 dimensions
print(arr.size)    # 6       -> 6 elements
print(arr.dtype)   # int64   -> data type of elements
