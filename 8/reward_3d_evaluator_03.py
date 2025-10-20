"""
檔名: reward_3d_evaluator_03.py
功能說明:
    設計獎勵函數，鼓勵生成符合原 2D 細節與工程標準的 3D 結構。
結果示意:
    輸入: 3D 狀態向量
    輸出: reward 分數
劇情比喻:
    李哥指導 AI：正確的立體形狀才會得到分數。
"""

import numpy as np

def compute_3d_reward(state_vector, target_vector):
    # 簡單相似度作為獎勵
    reward = np.dot(state_vector, target_vector)/(np.linalg.norm(state_vector)*np.linalg.norm(target_vector)+1e-8)
    return float(reward)

if __name__=='__main__':
    state = np.random.rand(125000)
    target = np.random.rand(125000)
    r = compute_3d_reward(state, target)
    print(f"Reward: {r:.4f}")
