"""
檔名: reward_shaping_rlhf_02.py
功能說明:
    將專家回饋整合進 RL 獎勵函數，提高 AI 生成策略的準確性。
結果示意:
    輸入: 調整指令與原始獎勵值
    輸出: 新獎勵值，例如: reward=1.2 -> reward=1.5
劇情比喻:
    AI 根據回饋調整策略，避免重複犯錯。
"""

def shaped_reward(base_reward, feedback):
    if feedback['action'] != 'no_change':
        return base_reward + 0.3
    return base_reward

if __name__=='__main__':
    base = 1.2
    fb = {'action':'adjust_hole','delta_x':5,'delta_y':0}
    new_reward = shaped_reward(base, fb)
    print(new_reward)  # 1.5