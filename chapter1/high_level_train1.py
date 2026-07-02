import torch

N , D_in , H , D_out = 64, 100 , 1000 , 10

x = torch.randn(N , D_in , device = torch.device('cpu') , dtype=torch.float)
y = torch.randn(N , D_out , device = torch.device('cpu') , dtype=torch.float)

model = torch.nn.Sequential(
    torch.nn.Linear(D_in , H) , 
    torch.nn.ReLU() , 
    torch.nn.Linear(H, D_out)
)

loss_func = torch.nn.MSELoss(reduction='sum')
optimizer = torch.optim.SGD(model.parameters() , lr= 1e-4)

for t in range(500):

    y_pred = model(x)

    loss = loss_func(y_pred , y)
    
    optimizer.zero_grad()

    loss.backward()

    optimizer.step()

for name , param in model.named_parameters():
    if param.requires_grad:
        print(name , param.data)