from numpy import random
x = random.choice([3,5,7,9], p=[0.1,0.2,0.3,0.4], size=(100))
print('X value ', x)

# Same example as above, but return a 2-D array with 3 rows, each containing 5 values.
y = random.choice([3, 5, 7, 9], p=[0.1, 0.2, 0.3, 0.4], size=(3, 5))

print('Y value ', y)

