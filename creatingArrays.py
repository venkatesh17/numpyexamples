import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))


# use tuple to create a Numpy array

arr1 = np.array((1, 2, 3, 4, 5))
print(arr1)

arr2 = np.array(42)
print(arr2, "-->", arr2.ndim)
print(' ')

arr3 = np.array([1, 2, 3, 4, 5])
print(arr3, "-->", arr3.ndim)
print(' ')

arr4 = np.array([[1, 2, 3], [5, 6, 7]])
print(arr4, "-->", arr4.ndim)
print(' ')

arr5 = np.array([[[1, 2, 3], [4, 5, 6]], [[9, 8, 7], [5, 4, 3]]])
print(arr5, '-->', arr5.ndim)
print(' ')

arr = np.array([1, 2, 3, 4], ndmin=5)
print(arr)
print('number of dimensions : ', arr.ndim)

