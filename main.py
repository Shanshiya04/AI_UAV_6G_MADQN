from environment.env import UAVEnvironment
from evaluation.metrics import NetworkMetrics

env = UAVEnvironment()

env.reset()

actions = {}

for uav in env.world.uavs:

    actions[uav.id] = 4

state, reward, done, _ = env.step(actions)

metrics = NetworkMetrics().calculate(env.world)

print("\n================ NETWORK METRICS ================\n")

for key, value in metrics.items():

    print(f"{key:25}: {value:.2f}")

print()

print("Total Reward :", round(reward,2))

print()

print("================ UAV REWARDS ================\n")

for uav in env.world.uavs:

    print(

        f"UAV {uav.id:2}"

        f" | Users={len(uav.connected_users):2}"

        f" | Reward={uav.total_reward:.2f}"

    )