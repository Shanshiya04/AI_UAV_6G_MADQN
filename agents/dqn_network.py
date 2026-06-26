"""
dqn_network.py

Deep Q Network using PyTorch
"""

import torch
import torch.nn as nn


class DQNNetwork(nn.Module):

    def __init__(self,
                 state_size,
                 action_size):

        super(DQNNetwork, self).__init__()

        self.network = nn.Sequential(

            nn.Linear(state_size, 128),

            nn.ReLU(),

            nn.Linear(128, 64),

            nn.ReLU(),

            nn.Linear(64, 32),

            nn.ReLU(),

            nn.Linear(32, action_size)

        )

    ##########################################################

    def forward(self, x):

        return self.network(x)