import pandas as pd
from torch.utils.data import Dataset

class custom_dataset(Dataset):
    def __init__(self , address):
        self.data = pd.read_csv(address)
        self.data.loc[self.data['species'] == 'Iris-setosa' , 'species'] = 0
        self.data.loc[self.data['species'] == 'Iris-versicolor' , 'species'] = 1
        self.data.loc[self.data['species'] == 'Iris-virginica' , 'species'] = 2
        self.data = self.data.apply(pd.to_numeric)
        self.data = self.data.values
        self.x = self.data[:, :4]
        self.y = self.data[:, 4]

    
    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        sample = (self.x[index , :] , self.y[index])
        return sample

iris_dataset = custom_dataset('./Datasets/iris/iris.csv')

# print(len(iris_dataset))

# for i in range(len(iris_dataset)):
#     print(i , iris_dataset[i][0] , iris_dataset[i][1])

# print(iris_dataset[6])

from torch.utils.data import random_split , DataLoader

iris_train , iris_test = random_split(iris_dataset , (120 , 30))
# print(iris_test[10])
dataloader = DataLoader(iris_train , batch_size=10 , shuffle=True)

for data , label in dataloader:
    print(data , label)
