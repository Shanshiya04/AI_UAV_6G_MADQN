"""
env.py

Main Reinforcement Learning Environment
"""
from environment.reward import RewardCalculator
from environment.world import World
from network.association import UserAssociation


class UAVEnvironment:

    def __init__(self):

        self.world = World()

        self.association = UserAssociation()

        self.current_step = 0

        self.max_steps = 100
        
        self.reward_engine = RewardCalculator()

    ###########################################################

    def reset(self):

        """
        Start a new episode.
        """

        self.current_step = 0

        self.world.generate_world()

        self.world.clear_connections()

        return self.get_state()

    ###########################################################

    def step(self, actions):

        """
        Execute one simulation step.

        actions:

        {
            1:0,
            2:3,
            ...
        }

        0 = Up
        1 = Down
        2 = Left
        3 = Right
        4 = Hover
        """

        self.current_step += 1

        # Move all UAVs
        for uav in self.world.uavs:

            action = actions.get(uav.id, 4)

            if action == 0:
                uav.move_up()

            elif action == 1:
                uav.move_down()

            elif action == 2:
                uav.move_left()

            elif action == 3:
                uav.move_right()

            else:
                uav.hover()

        # Connect users to best UAV
        self.association.associate(self.world)

        reward = self.reward_engine.calculate(self.world)

        done = False

        if self.current_step >= self.max_steps:
            done = True

        return self.get_state(), reward, done, {}

    ###########################################################

    def get_state(self):

        state = []

        for uav in self.world.uavs:

            state.extend(uav.get_state())

        return state