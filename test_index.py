#Indexing & Slicing#
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[0])      # 10
print(arr[-1])     # 50
print(arr[1:4])    # [20 30 40]

# 2D slicing
mat = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print(mat[0, 0])      # 1
print(mat[1:, 1:])    # [[5 6]
                      #  [8 9]]


#In summary:

#Indexing → get a single element by its position.

#Slicing → get a range or portion of elements.#