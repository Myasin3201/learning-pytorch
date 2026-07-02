from torch.utils.data.dataset import Dataset
import torch
import pandas as pd
from os import system
system('cls')

data = pd.read_csv('./Datasets/Data_for_UCI_named.csv')
data.loc[data['stabf'] == 'unstable' , 'stabf'] = 1
data.loc[data['stabf'] == 'stable' , 'stabf'] = 0
data = data.apply(pd.to_numeric)
data = data.values
print(data.shape)


class custom_dataset_Data_for_UCI_named(Dataset):

    def __init__(self , path):
        self.data = pd.read_csv(path)
        self.data.loc[self.data['stabf'] == 'unstable' , 'stabf'] = 1
        self.data.loc[self.data['stabf'] == 'stable' , 'stabf'] = 0
        self.data = self.data.apply(pd.to_numeric)
        self.data = self.data.values
        self.x = torch.tensor(self.data[:,:13]).float()
        self.y = torch.tensor(self.data[:,13]).long()
    
    def __len__(self):
        return self.data.shape
    
    def __getitem__(self, index):
        return (self.x[index , :] , self.y[index])

data = custom_dataset_Data_for_UCI_named('./Datasets/Data_for_UCI_named.csv')
print(data.__len__())