"""
檔名: evaluation_visualizer_05.py
功能說明:
    評估學習結果並可視化繪圖策略改善。
結果示意:
    顯示每回合畫布狀態以及總獎勵曲線
劇情比喻:
    李哥檢查 AI 的成長，看到每次學習後圖紙更精準。
"""

import matplotlib.pyplot as plt
from rl_environment_01 import DrawingEnv
from rl_agent_02 import RLAgent
from reward_function_03 import compute_reward

env = DrawingEnv()
agent = RLAgent()

num_episodes = 5
total_rewards = []
for ep in range(num_episodes):
    state = env.reset()
    for t in range(10):
        action = agent.select_action(state)
        state, _, _ = env.step(action)
    reward = compute_reward(state)
    total_rewards.append(reward)
    plt.imshow(state, cmap='gray')
    plt.title(f"Episode {ep+1}, Reward: {reward:.2f}")
    plt.show()

plt.plot(range(1,num_episodes+1), total_rewards)
plt.xlabel('Episode')
plt.ylabel('Reward')
plt.title('Learning Progress')
plt.show()
