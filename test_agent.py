from agents.dqn_agent import DQNAgent
import numpy as np

agent = DQNAgent()

state = np.random.rand(70)

action = agent.act(state)

print("Selected Action :", action)

print("Current Epsilon :", agent.epsilon)