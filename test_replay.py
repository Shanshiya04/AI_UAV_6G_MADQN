from agents.replay_buffer import ReplayBuffer

buffer = ReplayBuffer(100)

for i in range(20):

    state = [i] * 70

    action = i % 10

    reward = i * 5

    next_state = [i + 1] * 70

    done = False

    buffer.push(
        state,
        action,
        reward,
        next_state,
        done
    )

print("Replay Buffer Size :", len(buffer))

batch = buffer.sample(5)

print()

print("Sample Batch Size :", len(batch))

print()

print("First Sample")

print(batch[0])