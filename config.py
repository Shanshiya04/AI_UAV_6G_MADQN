"""
config.py

Central configuration file.

Changing values here changes the whole project.
"""

# ==========================
# Environment
# ==========================

WORLD_WIDTH = 1000          # meters
WORLD_HEIGHT = 1000         # meters

NUM_UAVS = 10
NUM_USERS = 50

# ==========================
# UAV Parameters
# ==========================

UAV_ALTITUDE = 150          # meters

MAX_POWER = 20              # dBm

MAX_BANDWIDTH = 100         # Resource Blocks

MAX_SPEED = 20              # meters per step

COMMUNICATION_RANGE = 300   # meters

# ==========================
# User Parameters
# ==========================

MIN_REQUIRED_RATE = 250     # kbps

# ==========================
# Reinforcement Learning
# ==========================

STATE_SIZE = 70

ACTION_SIZE = 10

LEARNING_RATE = 0.001

GAMMA = 0.99

EPSILON = 1.0

EPSILON_MIN = 0.05

EPSILON_DECAY = 0.995

MEMORY_SIZE = 5000

BATCH_SIZE = 32
TARGET_UPDATE = 20

# ==========================
# Training
# ==========================

EPISODES = 500

TIME_STEPS = 100

# ==========================
# Reward Weights
# ==========================

CONNECTED_USER_REWARD = 10

INTERFERENCE_PENALTY = 5

ENERGY_PENALTY = 2

LATENCY_PENALTY = 2