import numpy as np

arr1 = np.array([1, 2, 3])

arr2 = np.array([4, 5, 6])

arr = np.concatenate((arr1, arr2))


print(arr)


arr3 = np.array([[1, 2], [3, 4]])

arr4 = np.array([[5, 6], [7, 8]])

arr5 = np.concatenate((arr3, arr4), axis=0)

print(arr5)
arr6 = np.concatenate((arr3, arr4), axis=1)
print(arr6)

arr7 = np.stack((arr1, arr2), axis=1)
print(arr7)

arr8 = np.stack((arr1, arr2), axis=0)
print(arr8)

arr9 = np.hstack((arr1, arr2))
print(arr9)

arr10 = np.vstack((arr1, arr2))
print(arr10)

def concatenate1():
    print(arr10)