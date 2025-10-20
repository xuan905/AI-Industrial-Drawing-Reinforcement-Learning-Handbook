"""
檔名: action_space_3d_01.py
功能說明:
    定義 3D 生成的行動空間，包括線條、面、體素等操作。
結果示意:
    可用行動: 'line', 'face', 'voxel'，每個行動對應座標列表。
劇情比喻:
    李哥給 AI 一個「3D 魔法箱」，每個動作都能生成立體元素。
"""

import numpy as np

class ActionSpace3D:
    def __init__(self):
        self.actions = ['line', 'face', 'voxel']

    def sample(self):
        action_type = np.random.choice(self.actions)
        if action_type == 'line':
            coords = np.random.randint(0,50,size=6).tolist()  # x1,y1,z1,x2,y2,z2
        elif action_type == 'face':
            coords = np.random.randint(0,50,size=9).tolist()  # 三個頂點 x,y,z
        else:  # voxel
            coords = np.random.randint(0,50,size=3).tolist()  # x,y,z
        return {'type': action_type, 'coords': coords}

if __name__=='__main__':
    space = ActionSpace3D()
    action = space.sample()
    print(action)  # {'type': 'face', 'coords':[x1,y1,z1,x2,y2,z2,x3,y3,z3]}