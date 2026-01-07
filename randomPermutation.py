# import random
# from numpy import random
import numpy as np

arr = np.array([1,2,3,4,5,6,7])

np.random.shuffle(arr)
#The shuffle() method makes changes to the original array.
print(arr)

# Generate a random permutation of elements of following array:
# The permutation() method returns a re-arranged array (and leaves the original array un-changed).
print(np.random.permutation(arr))