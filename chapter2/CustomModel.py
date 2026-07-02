import torch
import torch.nn as nn
import torch.nn.functional as F

#hyperparameters
hl = 10

class Net(nn.Module):
    def __init__(self, unmber_of_features , number_of_out):
        super(Net, self).__init__()
        self.fc1 = nn.Linear(unmber_of_features, hl)
        self.fc2 = nn.Linear(hl, number_of_out)

    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x