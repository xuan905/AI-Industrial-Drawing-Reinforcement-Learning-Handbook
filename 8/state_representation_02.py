"""
檔名: state_representation_02.py
功能說明:
    建立 3D 狀態表示，包括點雲、網格與特徵向量。
結果示意:
    輸入: 當前 3D 模型狀態
    輸出: 狀態向量 np.array([...])
劇情比喻:
    AI 學會同時感知空間位置與形狀細節。
"""

import numpy as np

class State3D:
    def __init__(self, size=(50,50,50)):
        self.size = size
        self.grid = np.zeros(size)

    def update(self, action):
        coords = action['coords']
        if action['type'] == 'voxel':
            x,y,z = coords
            self.grid[z,y,x] = 1
        # line 或 face 可視化為點雲簡化
        return self.get_state_vector()

    def get_state_vector(self):
        return self.grid.flatten()

if __name__=='__main__':
    state = State3D()
    action = {'type':'voxel','coords':[10,20,5]}
    vec = state.update(action)
    print(f"State vector length: {len(vec)}")  # 125000