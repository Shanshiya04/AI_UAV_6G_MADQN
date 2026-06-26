import torch

from agents.dqn_network import DQNNetwork

from config import STATE_SIZE
from config import ACTION_SIZE

network = DQNNetwork(

    STATE_SIZE,

    ACTION_SIZE

)

sample = torch.rand(1, STATE_SIZE)

output = network(sample)

print(output)

print()

print("Output Shape :", output.shape)