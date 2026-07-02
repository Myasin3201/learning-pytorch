import torch

scalar = torch.tensor(1)
print(scalar)

vector = torch.tensor([[1,2,3] , 
                       [4,5,6]])
print(vector)

matrix = torch.tensor([[1,2,3] , 
                       [4,5,6]])
print(matrix)

tensor = torch.tensor([
                        [[1,2,3] , 
                         [4,5,6]] , 

                         [[7,8,9],
                          [10,11,12]]
                        ])
print(tensor)

tensor4d = torch.tensor([
                        [[[1,2,3] , 
                         [4,5,6]] , 
                         [[1,2,3] , 
                         [4,5,6]]] , 
                         [[[1,2,3] , 
                         [4,5,6]] , 
                         [[1,2,3] , 
                         [4,5,6]]]
                        ])
print(tensor4d)

x = torch.CharTensor([[[1, 2,  3],
                       [4, 5,  6]],
                      [[5, 1, -10],
                       [8, 2,  3]]])

print(x)
print(x[0][1][2])
print(x[0, 1, 2])
print(x[1])
print(x[1, 1])
print(x[1, :, 1:])
print(x[:, :, 1:])
print(x[1, :, :2])

x[1, :, :2] = torch.CharTensor([[0, 1],
                                [2, 3]])
print(x)
# write float and integer ,... you can use book

s = torch.FloatTensor([[1,2,3] , [4,5,6]])
print(s)
w = torch.IntTensor(2,4).zero_()
print(w)