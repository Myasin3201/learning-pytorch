import numpy as np
a = np.array([1,2,3,4])
print(a)
a = np.array([[1,2,3],[4,5,6]])
print(a[1,2])

print(np.zeros((5 , 10)))
print(np.ones((5 , 10)))
print(np.full((2,2) , 5))
print(np.eye(2))
print(np.random.random((3,3)))

a = np.array([[1,2,3,4] , [5,6,7,8] , [9,10,11,12]])

print(a[:2 , 1:3])
print(a[a>5])


s = np.array([[np.arange(4)] , [np.arange(4,8)]] , dtype=np.int64)
print(s)