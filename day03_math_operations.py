import numpy as np

array1 = np.array([1,3,5,7,9])
array2= np.array([10,20,30,40,50])

print(array1 * array2)
print(array1 + array2)
print( array1 ** 2)

print("sqr",np.sqrt(array1))
print("log",np.log(array1))
print("exp",np.exp(array1))

m = np.array([[1, 2, 3],
              [4, 5, 6]])

print(m * 2)
print(m + np.array([10, 20, 30]))

#practic questions 

prices = np.array([100, 200, 300])
tax = prices * 1.1
print(tax)

temps_c = np.array([0, 20, 37, 100])
fh= temps_c*9/5+32
print(fh)

ones = np.ones((4,3))
one= ones + [1,2,3]
print(one)
print(np.sqrt([[1, 4, 9, 16, 25]]))