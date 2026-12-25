import numpy as np

array1 = np.array([1,3,5,6])

print(array1)
print(array1*2)

array2=np.array([[1,2,3],
                [4,5,6]])
print(array2)
print(array2.shape)
print(array2.ndim)

c = np.array([1, 2, 3.5])
print(c)
print(c.dtype)

d=np.arange(0,10,2)
print(d)
e=np.linspace(0, 1, 5)
print(e)

f=np.ones((3,3),dtype=int)*7
print(f)
print(f.astype(float))

g=np.arange(10,50)
print(g)

h=np.linspace(0,100,10)
print(h)