''' abstract'''
# produce:
# model , loss_func , optimizer
# in loop:
# model predict , loss_func , optimizer zero grad , loss backward , optimizer step

import torch 
import torch.nn as nn


N , D_in , H , D_out = 64 , 1000 , 100 , 10

x = torch.randn(N , D_in)
y = torch.randn(N , D_out)

model = nn.Sequential(
    nn.Linear(D_in , H) , 
    nn.ReLU() , 
    nn.Linear(H, D_out)
)
loss_func = nn.MSELoss(reduction='sum')
optimizer = torch.optim.SGD(model.parameters() , lr = 1e-4)

for t in range(500):
    y_pred = model(x)

    loss = loss_func(y_pred , y)
    print(t , ':' , loss.item())
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()


