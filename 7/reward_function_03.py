"""
檔名: reward_function_03.py
功能說明:
    設計獎勵函數，鼓勵符合工程標準的繪圖結果。
結果示意:
    輸入: 畫布狀態
    輸出: reward 分數
劇情比喻:
    李哥教 AI 知道什麼是「畫得好」，並給予分數獎勵。
"""

def compute_reward(canvas):
    # 模擬獎勵: 畫布上非零像素越多，獎勵越高
    reward = canvas.sum() / (canvas.shape[0]*canvas.shape[1])
    return reward

if __name__=='__main__':
    import numpy as np
    canvas = np.zeros((100,100))
    canvas[10:20, 10:20] = 1
    r = compute_reward(canvas)
    print(f"Reward: {r:.2f}")  # Reward: 0.01
