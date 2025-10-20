"""
檔名: training_3d_generator_05.py
功能說明:
    建立訓練迴圈與策略更新，生成最佳 3D 模型。
結果示意:
    每回合輸出: 總獎勵值與最終 3D 狀態向量
劇情比喻:
    AI 循環學習，逐步生成精準立體模型。
"""
import numpy as np
from simulation_environment_04 import SimulationEnv3D
from action_space_3d_01 import ActionSpace3D
from state_representation_02 import State3D
from reward_3d_evaluator_03 import compute_3d_reward

num_episodes = 3
env = SimulationEnv3D()
action_space = ActionSpace3D()

for ep in range(num_episodes):
    state_vec = env.reset()
    total_reward = 0
    for t in range(10):
        action = action_space.sample()
        new_state_vec = env.step(action)
        # 假設目標是全 1 向量簡化
        target_vec = np.ones_like(new_state_vec)
        reward = compute_3d_reward(new_state_vec, target_vec)
        total_reward += reward
        state_vec = new_state_vec
    print(f"Episode {ep+1}, Total Reward: {total_reward:.4f}")
