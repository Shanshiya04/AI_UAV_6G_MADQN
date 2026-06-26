"""
dqn_agent.py

Deep Q Network Agent
"""

import random
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

from agents.dqn_network import DQNNetwork
from agents.replay_buffer import ReplayBuffer

from config import (
    STATE_SIZE,
    ACTION_SIZE,
    LEARNING_RATE,
    GAMMA,
    EPSILON,
    EPSILON_MIN,
    EPSILON_DECAY,
    MEMORY_SIZE,
    BATCH_SIZE
)


class DQNAgent:

    def __init__(self):

        self.state_size = STATE_SIZE
        self.action_size = ACTION_SIZE

        self.gamma = GAMMA

        self.epsilon = EPSILON
        self.epsilon_min = EPSILON_MIN
        self.epsilon_decay = EPSILON_DECAY

        self.batch_size = BATCH_SIZE

        # Main Network
        self.model = DQNNetwork(
            self.state_size,
            self.action_size
        )

        # Target Network
        self.target_model = DQNNetwork(
            self.state_size,
            self.action_size
        )

        self.target_model.load_state_dict(
            self.model.state_dict()
        )

        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=LEARNING_RATE
        )

        self.loss_function = nn.MSELoss()

        self.memory = ReplayBuffer(MEMORY_SIZE)

    ###########################################################

    def act(self, state):

        if random.random() < self.epsilon:

            return random.randint(
                0,
                self.action_size - 1
            )

        state = torch.FloatTensor(state).unsqueeze(0)

        with torch.no_grad():

            q_values = self.model(state)

        return torch.argmax(q_values).item()

    ###########################################################

    def remember(
        self,
        state,
        action,
        reward,
        next_state,
        done
    ):

        self.memory.push(
            state,
            action,
            reward,
            next_state,
            done
        )

    ###########################################################

    def learn(self):

        """
        Train DQN
        """

        if len(self.memory) < self.batch_size:

            return None

        batch = self.memory.sample(
            self.batch_size
        )

        states = []
        targets = []

        for (
            state,
            action,
            reward,
            next_state,
            done
        ) in batch:

            state_tensor = torch.FloatTensor(state)

            next_tensor = torch.FloatTensor(next_state)

            target = self.model(
                state_tensor
            ).detach()

            if done:

                target[action] = reward

            else:

                future_q = torch.max(

                    self.target_model(
                        next_tensor
                    )

                ).item()

                target[action] = reward + \
                    self.gamma * future_q

            states.append(state)

            targets.append(target.numpy())

        states = torch.FloatTensor(
            np.array(states)
        )

        targets = torch.FloatTensor(
            np.array(targets)
        )

        prediction = self.model(states)

        loss = self.loss_function(
            prediction,
            targets
        )

        self.optimizer.zero_grad()

        loss.backward()

        self.optimizer.step()

        return loss.item()

    ###########################################################

    def update_target_network(self):

        self.target_model.load_state_dict(
            self.model.state_dict()
        )

    ###########################################################

    def decay_epsilon(self):

        if self.epsilon > self.epsilon_min:

            self.epsilon *= self.epsilon_decay

            if self.epsilon < self.epsilon_min:

                self.epsilon = self.epsilon_min