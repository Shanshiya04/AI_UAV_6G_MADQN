import numpy as np

from agents.dqn_agent import DQNAgent

agent = DQNAgent()

# Fill replay memory

for i in range(100):

    state = np.random.rand(70)

    action = np.random.randint(10)

    reward = np.random.uniform(-10,10)

    next_state = np.random.rand(70)

    done = False

    agent.remember(

        state,

        action,

        reward,

        next_state,

        done

    )

print("Memory Size :", len(agent.memory))

loss = agent.learn()

print("Loss :", loss)