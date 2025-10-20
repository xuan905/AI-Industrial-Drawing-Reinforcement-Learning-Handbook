"""
檔名: training_loop_04.py
功能說明:
    建立訓練迴圈，讓 AI 循環學習並更新策略。
結果示意:
    每回合輸出: 當前獎勵值
劇情比喻:
    AI 透過一次次嘗試與獎勵，慢慢變得更熟練。
"""

from rl_environment_01 import DrawingEnv
from rl_agent_02 import RLAgent
from reward_function_03 import compute_reward

env = DrawingEnv()
agent = RLAgent()

num_episodes = 5
for ep in range(num_episodes):
    state = env.reset()
    done = False
    total_reward = 0
    for t in range(10):  # 每回合10步
        action = agent.select_action(state)
        state, reward, done = env.step(action)
        reward = compute_reward(state)
        total_reward += reward
    print(f"Episode {ep+1}, Total Reward: {total_reward:.2f}")
