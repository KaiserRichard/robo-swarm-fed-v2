# core_rl/network.py

import torch
import torch.nn as nn
import copy

class DDQNNetwork(nn.Module):
    def __init__(self, state_dim: int, action_dim: int):
        super().__init__()

        self.online = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, 32),
            nn.ReLU(),
            nn.Linear(32, action_dim)
        )

        self.target = copy.deepcopy(self.online)

        for p in self.target.parameters():
            p.requires_grad = False
        
        
    def forward(self, x, model="online"):
        if model == "online":
            return self.online(x)
        
        elif model == "target":
            return self.target(x)

        else:
            return ValueError("Model must be 'online' or 'target' " )