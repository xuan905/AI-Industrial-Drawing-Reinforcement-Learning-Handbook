"""
檔名: multimodal_refinement_05.py
功能說明:
    融合文字、圖像和 CAD 特徵進行生成與回饋優化，提升多模態理解與生成準確度。
結果示意:
    原生成: 螺孔位置偏左
    使用者回饋: '向右10mm'
    AI 修正後: 螺孔正確定位
劇情比喻:
    AI 學會自我修正與微調，像工匠精修每件作品。
"""

import numpy as np

class MultimodalRefiner:
    def __init__(self):
        self.history = []

    def refine_action(self, cad_action: dict, feedback: str) -> dict:
        # 簡單根據文字偏移調整
        if '右' in feedback:
            cad_action['coords'][0] += 10
        if '左' in feedback:
            cad_action['coords'][0] -= 10
        if '上' in feedback:
            cad_action['coords'][1] += 10
        if '下' in feedback:
            cad_action['coords'][1] -= 10
        self.history.append({'action': cad_action.copy(), 'feedback': feedback})
        return cad_action

if __name__=='__main__':
    action = {'type':'hole','coords':[0,50],'diameter':'M6'}
    refiner = MultimodalRefiner()
    adjusted = refiner.refine_action(action, '向右10mm')
    print(adjusted)  # {'type': 'hole','coords':[10,50],'diameter':'M6'}
