"""
檔名: rl_environment_01.py
功能說明:
    建立繪圖強化學習環境，定義狀態、行動空間與圖形觀察。
結果示意:
    狀態: 當前畫布狀態矩陣
    行動: 畫一條線或加一個孔
劇情比喻:
    李哥給 AI 一個「畫布操場」，每個動作都可以觀察結果。
"""

import numpy as np

class DrawingEnv:
    def __init__(self, width=100, height=100):
        self.width = width
        self.height = height
        self.canvas = np.zeros((height, width))  # 0 表示空白

    def reset(self):
        self.canvas = np.zeros((self.height, self.width))
        return self.canvas

    def step(self, action):
        # action: {'type':'line'/'hole','coords':[x1,y1,x2,y2]}
        if action['type'] == 'line':
            x1,y1,x2,y2 = action['coords']
            self.canvas[min(y1,y2):max(y1,y2)+1, min(x1,x2):max(x1,x2)+1] = 1
        elif action['type'] == 'hole':
            x,y = action['coords']
            self.canvas[y-1:y+2, x-1:x+2] = 1
        reward = 0  # 初始化獎勵
        done = False
        return self.canvas, reward, done

if __name__=='__main__':
    env = DrawingEnv()
    state = env.reset()
    print(state.shape)  # (100, 100)