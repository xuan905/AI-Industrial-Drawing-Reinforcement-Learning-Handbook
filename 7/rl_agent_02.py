"""
檔名: rl_agent_02.py
功能說明:
    設計 RL 代理，能根據觀察選擇最佳動作。
結果示意:
    輸入: 當前畫布狀態
    輸出: 選擇的動作 {'type':'line','coords':[x1,y1,x2,y2]}
劇情比喻:
    AI 成為小畫家，決定下一筆該怎麼畫。
"""

import numpy as np

class RLAgent:
    def __init__(self, action_space=['line','hole']):
        self.action_space = action_space

    def select_action(self, state):
        # 模擬簡單策略: 隨機選擇行動類型與座標
        action_type = np.random.choice(self.action_space)
        if action_type == 'line':
            coords = np.random.randint(0, state.shape[0], size=4).tolist()
        else:
            coords = np.random.randint(0, state.shape[0], size=2).tolist()
        return {'type': action_type, 'coords': coords}

if __name__=='__main__':
    from rl_environment_01 import DrawingEnv
    env = DrawingEnv()
    agent = RLAgent()
    state = env.reset()
    action = agent.select_action(state)
    print(action)  # {'type': 'hole', 'coords':[12, 45]}
