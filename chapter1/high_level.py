import torch
import os


N , D_in , H , D_out = 64 , 1000 , 100 , 10

x , y = torch.randn(N , D_in) , torch.randn(N , D_out)

model = torch.nn.Sequential(
    torch.nn.Linear(D_in , H), 
    torch.nn.ReLU() , 
    torch.nn.Linear(H , D_out)
)

loss_func = torch.nn.MSELoss(reduction = 'sum')

learning_rate = 1e-4

optimizer = torch.optim.SGD(model.parameters() , lr = learning_rate)

for t in range(500):

    y_pred = model(x)

    loss = loss_func(y_pred , y)

    optimizer.zero_grad()

    loss.backward()

    optimizer.step()


os.system('cls')
for name , param in model.named_parameters():
    if param.requires_grad:
        print(name , param.data)

