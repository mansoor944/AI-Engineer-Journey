import numpy as np

m = np.array([[1, 2, 3],
              [4, 5, 6]])


print(m.sum())
print(m.mean())
print(m.min())
print(m.max())


#along with axis
print(m.sum(axis=0))
print(m.sum(axis=1))


#for position of highest number
x = np.array([3, 9, 2, 11, 5])
print(x.argmax())
print(x.argmin())


#reshapeing of arreys
a = np.arange(12)
print(a)
print(a.reshape(3, 4))
print(a.reshape(2, 6))


#-1 shortcut
print("-------------")
print(a.reshape(2, -1))   # NumPy works out the columns: 6
print(a.reshape(-1, 3))   # NumPy works out the rows: 4


#flattern and transpose 
print("-------------")
m = np.array([[1, 2, 3],
              [4, 5, 6]])

print(m.flatten())
print(m.T)


#joining arreys
print("-------------")
p = np.array([[1, 2],
              [3, 4]])

print(np.vstack([p, p])) #joins vertcally
print(np.hstack([p, p])) #joins horizantaly

print("-------------")


#Practice questions 

z=np.arange(1, 21).reshape(4, 5)
print(z)
print(z.sum(axis=1))
print(z.mean(axis=0))


print("-------------")

x=np.array([3, 9, 2, 11, 5])
print(x.argmin())


print("-------------")

zz=np.arange(24)

print(zz.reshape(4, 6))
print(zz.reshape(6, -1))
print(zz.reshape(2, 3, 4))