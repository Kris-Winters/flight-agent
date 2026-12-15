import torch
from torch import nn
import torch.nn.functional as F


class NN(nn.Module):
    def __init__(self):
        super().__init__()
        
        self.hidden1 = nn.Linear(in_features=5,out_features=9)
        self.hidden2 = nn.Linear(in_features=9,out_features=9)
        self.layer1 = nn.Linear(in_features=9,out_features=1)


    def forward(self, x):
        x = F.relu(self.hidden1(x))
        x =F.relu(self.hidden2(x))
        x = F.sigmoid(self.layer1(x))
        return x
