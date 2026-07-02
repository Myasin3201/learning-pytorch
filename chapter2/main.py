import torch
import torch.nn as nn

from CustomDataset import custom_dataset_Data_for_UCI_named
from CustomModel import Net
from CustomLoss import msel_loss

lr=0.01
num_epoch = 100
number_of_features=13
number_of_out=2

my_model = Net(number_of_features,number_of_out)

mydataset = custom_dataset_Data_for_UCI_named('./Datasets/Data_for_UCI_named.csv')
number_of_train=(0.7*len(mydataset)).__int__()
number_of_test=(0.2*len(mydataset)).__int__()
number_of_valid=(0.1*len(mydataset)).__int__()

from torch.utils.data import random_split, DataLoader

custom_train, custom_valid, custom_test = random_split(mydataset, [number_of_train,number_of_valid,number_of_test])

dataloader = DataLoader(custom_train, batch_size=10, shuffle=True)

criterion = msel_loss(0.3,0.4)
optimizer = torch.optim.Adam(my_model.parameters(), lr=lr)

loss_total = list()
for epoch in range(num_epoch):
    #print(epoch)

    #--------------------------------------------feedforward - backprop------------------------------------------------
    for data_batch, label_batch in dataloader:
        optimizer.zero_grad()

    # out=my_model(iris_dataset.x[iris_train.indices])
    # loss = criterion(out, iris_dataset.y[iris_train.indices])

        out = my_model(data_batch)
        loss = criterion(out,label_batch)
        loss.backward()
        optimizer.step()


    # show accelerate every 50 times
    if (epoch) % 1 == 0:
        out = my_model(mydataset.x[custom_valid.indices,:number_of_features])
        _, predicted = torch.max(out.data, 1)
        label_v = mydataset.y[custom_valid.indices]
        loss_v = criterion(out, label_v)
        print('Epoch [%d/%d] Train Loss: %.4f' % (epoch + 1, num_epoch, loss.item()))
        print('Epoch [%d/%d] Valid Loss: %.4f' % (epoch + 1, num_epoch, loss_v.item()))
        acc = (100 * torch.sum(label_v == predicted) /number_of_valid)
        print('Accuracy of the network in Validation %.4f %%' %acc)
        loss_total.append([loss, loss_v])
        # if loss_v < 0.01 and loss < 0.01 and acc > 98:
        #     break


#split x and y (feature and target)

X=mydataset.x[custom_test.indices]
Y=mydataset.y[custom_test.indices]
# calculate out
out = my_model(X)
_, predicted = torch.max(out.data, 1)

#get accuration
print('Accuracy of the network %.4f %%' % (100 * torch.sum(Y==predicted) / number_of_test))

