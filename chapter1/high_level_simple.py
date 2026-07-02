import torch
import os

x = torch.randn(10,3)
y = torch.randn(10,2)

fc = torch.nn.Linear(3,2)
print('w: ' , fc.weight)
# print('b: ' , fc.bias)

loss_func = torch.nn.MSELoss()
optimizer = torch.optim.SGD(fc.parameters() , lr = 0.01)

y_pred = fc(x)
# print(y_pred)

loss_val = loss_func(y_pred , y)
# os.system('cls')
# print(loss_val.item())

loss_val.backward()
# print(fc.weight.grad)
# print(fc.bias.grad)

optimizer.step()
print(fc.weight)