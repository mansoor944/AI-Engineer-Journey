import numpy as np

marks = np.array([10,20,50,69,30,80,15])

print(marks[1])
print(marks[1:5])
print(marks[3:7:2])

numbers=np.array([[1, 3, 5],
                  [4, 7, 1],
                  [2, 4, 9]])

print(numbers[2, 2])

print(numbers[:,1])
print(numbers[2,:])

print(numbers[1:, 0:2])


m = np.arange(1,21)
print(m[m%2==0])

arrey = np.array([1,2,3,4,5])
print(arrey[::-1])

jj= np.arange(1,26).reshape(5,5)
print(jj[1:4,1:4])
print(jj[:,4])

gg=np.array([5, 12, 7, 20, 3, 15])
print(gg[gg>10])

kk=np.array([3, -1, 4, -5, 9])
kk[kk<0]=1
print(kk)