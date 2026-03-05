# core_rl/dqn_trainer.py
import torch
import torch.optim as optim
import torch.nn as nn
import numpy as np
from core_rl.network import DDQNNetwork

class DQNTrainer:
    def __init__(self, state_dim, action_dim, replay_buffer, config):
        self.device = config["device"]
        # action_dim and state_dim belong to the environment, not the algorithm
        self.action_dim = action_dim

        # Training hyperparameters:
        self.gamma = config["training"]["gamma"]
        self.batch_size = config["training"]["batch_size"]
        self.sync_every = config["training"]["sync_every"]
        self.curr_step = 0 
        
        # Exploration hyperparameters:
        self.exploration_rate = config["exploration"]["epsilon_start"]
        self.exploration_rate_decay = config["exploration"]["epsilon_decay"]
        self.exploration_rate_min = config["exploration"]["epsilon_min"]

        # Network 
        self.net = DDQNNetwork(state_dim, action_dim).to(self.device)
        
        self.optimizer = optim.Adam(
            self.net.online.parameters(),
            lr=config["training"]["learning_rate"]
        )

        self.loss_fn = nn.MSELoss()
