"""
檔名: multimodal_feedback_refiner_05.py
功能說明:
    透過使用者回饋修正 AI 繪圖結果（多模態強化學習），優化生成幾何的精準度。
結果示意:
    原生成: 孔偏左
    使用者回饋: '孔再往右10mm'
    AI 調整後: 孔位置正確
劇情比喻:
    李哥讓 AI 學會自我反省與打磨，就像工匠精修每件作品。
"""

class MultimodalFeedbackRefiner:
    def __init__(self):
        self.history = []  # 保存圖形和回饋歷程

    def apply_feedback(self, cad_action:dict, feedback:str) -> dict:
        # 解析簡單偏移回饋
        if '右' in feedback:
            cad_action['coords'][0] += 10
        if '左' in feedback:
            cad_action['coords'][0] -= 10
        if '上' in feedback:
            cad_action['coords'][1] += 10
        if '下' in feedback:
            cad_action['coords'][1] -= 10
        self.history.append({'action':cad_action,'feedback':feedback})
        return cad_action

if __name__=='__main__':
    action = {'type':'hole','coords':[0,50],'diameter':'M6'}
    refiner = MultimodalFeedbackRefiner()
    adjusted = refiner.apply_feedback(action, '孔再往右10mm')
    print(adjusted)  # {'type': 'hole', 'coords': [10,50], 'diameter': 'M6'}
