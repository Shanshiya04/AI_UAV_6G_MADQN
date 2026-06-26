"""
trainer.py

Complete DQN Trainer
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import torch

from agents.dqn_agent import DQNAgent
from environment.env import UAVEnvironment


class Trainer:

    def __init__(self):

        self.env = UAVEnvironment()

        self.agent = DQNAgent()

        self.reward_history = []

        self.loss_history = []

        os.makedirs("models", exist_ok=True)

        os.makedirs("results", exist_ok=True)

    ##################################################

    def train(self, episodes=100):

        best_reward = float("-inf")

        for episode in range(episodes):

            state = self.env.reset()

            total_reward = 0

            done = False

            episode_loss = 0

            steps = 0

            while not done:

                action = self.agent.act(state)

                actions = {}

                for uav in self.env.world.uavs:

                    actions[uav.id] = action % 5

                next_state, reward, done, _ = self.env.step(actions)

                self.agent.remember(
                    state,
                    action,
                    reward,
                    next_state,
                    done
                )

                loss = self.agent.learn()

                if loss is not None:

                    episode_loss += loss

                state = next_state

                total_reward += reward

                steps += 1

            self.agent.decay_epsilon()

            self.agent.update_target_network()

            avg_loss = episode_loss / max(steps, 1)

            self.reward_history.append(total_reward)

            self.loss_history.append(avg_loss)

            print(
                f"Episode {episode+1:3} | "
                f"Reward={total_reward:.2f} | "
                f"Loss={avg_loss:.4f} | "
                f"Epsilon={self.agent.epsilon:.3f}"
            )

            # Save best model
            if total_reward > best_reward:

                best_reward = total_reward

                torch.save(
                    self.agent.model.state_dict(),
                    "models/best_model.pth"
                )

        self.save_results()

    ##################################################

    def save_results(self):

        df = pd.DataFrame({

            "Episode": range(
                1,
                len(self.reward_history) + 1
            ),

            "Reward": self.reward_history,

            "Loss": self.loss_history

        })

        df.to_csv(
            "results/training_log.csv",
            index=False
        )

        plt.figure(figsize=(10,5))

        plt.plot(self.reward_history)

        plt.xlabel("Episode")

        plt.ylabel("Reward")

        plt.title("Training Reward")

        plt.grid(True)

        plt.savefig(
            "results/reward_plot.png"
        )

        plt.close()

        plt.figure(figsize=(10,5))

        plt.plot(self.loss_history)

        plt.xlabel("Episode")

        plt.ylabel("Loss")

        plt.title("Training Loss")

        plt.grid(True)

        plt.savefig(
            "results/loss_plot.png"
        )

        plt.close()

        print("\nTraining Finished")

        print("Model Saved : models/best_model.pth")

        print("CSV Saved   : results/training_log.csv")

        print("Graphs Saved: results/")
