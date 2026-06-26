"""
world.py

Creates the simulation environment.
"""

import random

from config import (
    WORLD_WIDTH,
    WORLD_HEIGHT,
    NUM_UAVS,
    NUM_USERS
)

from environment.uav import UAV
from environment.user import User


class World:

    def __init__(self):

        self.width = WORLD_WIDTH
        self.height = WORLD_HEIGHT

        self.uavs = []
        self.users = []

    ###############################################################

    def generate_world(self):

        """
        Generate UAVs and Users randomly.
        """

        self.uavs = []
        self.users = []

        # ----------------------------
        # Create UAVs
        # ----------------------------

        for i in range(NUM_UAVS):

            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)

            uav = UAV(i + 1, x, y)

            self.uavs.append(uav)

        # ----------------------------
        # Create Users
        # ----------------------------

        for i in range(NUM_USERS):

            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height)

            user = User(i + 1, x, y)

            self.users.append(user)

    ###############################################################

    def reset(self):

        """
        Reset environment before every episode.
        """

        self.generate_world()

    ###############################################################

    def get_uavs(self):

        return self.uavs

    ###############################################################

    def get_users(self):

        return self.users

    ###############################################################

    def display_world_summary(self):

        print("\n")
        print("=" * 60)
        print("WORLD SUMMARY")
        print("=" * 60)

        print(f"World Size : {self.width} x {self.height}")

        print(f"Number of UAVs : {len(self.uavs)}")

        print(f"Number of Users : {len(self.users)}")

        print("=" * 60)

    ###############################################################

    def print_uavs(self):

        print("\n")

        print("--------------- UAVs ----------------")

        for uav in self.uavs:

            print(uav)

    ###############################################################

    def print_users(self):

        print("\n")

        print("--------------- USERS ----------------")

        for user in self.users:

            print(user)

    ###############################################################

    def get_nearest_uav(self, user):

        """
        Returns nearest UAV for a given user.
        """

        nearest = None

        min_distance = float("inf")

        for uav in self.uavs:

            d = uav.distance_to(user)

            if d < min_distance:

                min_distance = d

                nearest = uav

        return nearest

    ###############################################################

    def clear_connections(self):

        """
        Remove all previous user connections.
        """

        for uav in self.uavs:

            uav.reset_connections()

        for user in self.users:

            user.disconnect()
