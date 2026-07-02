
# uci machine learning dataset 

import pandas as pd
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

datatrain = pd.read_csv('./Datasets/iris/iris_train.csv')

datatrain.loc[datatrain['species'] == 'Iris-setosa' , 'species'] = 0
datatrain.loc[datatrain['species'] == 'Iris-versicolor' , 'species'] = 1
datatrain.loc[datatrain['species'] == 'Iris-virginica' , 'species'] = 2
datatrain = datatrain.apply(pd.to_numeric)


datatrain = datatrain.values

# validation
# val = np.random.randint(1 , 120 , (20,))
# datavalid = datatrain[val , :]
# datatrain = np.delete(datatrain , [val] , axis=0)
# xvalid = datavalid[:, :4]
# yvalid = datavalid[:, 4]
# xvalid = torch.tensor(xvalid).float()
# yvalid = torch.tensor(yvalid).long()

### you can do this !!!!
val_idx = np.random.randint(0,120 , 20)
train_idx = list()
for i in range(120):
    if not i in val_idx:
        train_idx.append(i)
print(f'val index: {val_idx}')
print(f'train index: {train_idx}')
datavalid = datatrain[val_idx , :]
datatrain = datatrain[train_idx , :]
xvalid = datavalid[:, :4]
yvalid = datavalid[:, 4]

xtrain = datatrain[:, :4]
ytrain = datatrain[:,4]

# build model 
lr = 0.01
hl = 10
num_epoch  = 500

class Net(nn.Module):
    def __init__(self):
        super(Net , self).__init__()
        self.fc1 = nn.Linear(4 , hl)
        self.fc2 = nn.Linear(hl , 3)

    def forward(self , x):
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x
    
net = Net()

# loss , optim
loss_func = nn.CrossEntropyLoss()
optim = torch.optim.SGD(net.parameters() , lr = lr)

# train
for epoch in range(num_epoch): 
    X = torch.tensor(xtrain).float()
    Y = torch.tensor(ytrain).long()

    y_pred = net.forward(X)
    loss = loss_func(y_pred , Y)

    optim.zero_grad()
    loss.backward()
    optim.step()
    if epoch % 50 == 0:
        ...
        print(f'epoch: {epoch + 1} , loss: {loss:.2f}')
        xvalid = torch.tensor(xvalid).float()
        yvalid = torch.tensor(yvalid).long()

        outValid = net.forward(xvalid)
        _ , predValid = torch.max(outValid.data , 1)
        print(100 * torch.sum(predValid == yvalid)/(20))




# test

datatest = pd.read_csv('./Datasets/iris/iris_test.csv')

datatest.loc[datatest['species'] == 'Iris-setosa' , 'species'] = 0
datatest.loc[datatest['species'] == 'Iris-versicolor' , 'species'] = 1
datatest.loc[datatest['species'] == 'Iris-virginica' , 'species'] = 2
datatest = datatest.apply(pd.to_numeric)


datatest = datatest.values

xtest = datatest[:, :4]
ytest = datatest[:,4]

X = torch.tensor(xtest).float()
Y = torch.tensor(ytest).long()

out = net.forward(X)
_ , pred = torch.max(out.data , 1)
print(Y)
print(torch.sum(pred == Y)/(30))
# print(f'accuracy is:{torch.sum(Y == out)/30}')

# print(datatrain)