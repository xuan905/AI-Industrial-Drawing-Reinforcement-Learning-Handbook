"""
功能說明：
使用 Transformer 的「注意力機制」模擬 AI 如何理解句中關聯。
這裡用簡化矩陣模擬 self-attention 計算。

結果示意：
句子：「孔屬於零件A」
注意力矩陣顯示「孔」與「零件A」關聯最高。

劇情比喻：
李哥說：「AI，當我說『孔屬於零件A』，你要注意孔和零件A的關係。」
AI 學會「注意」誰跟誰有關，這是理解的起點。
"""

import numpy as np

tokens = ["孔", "屬於", "零件A"]
# 簡化的關聯矩陣 (attention weights)
attention = np.array([
    [0.7, 0.2, 0.9],
    [0.2, 0.6, 0.3],
    [0.9, 0.3, 0.7]
])

if __name__ == "__main__":
    print("Tokens:", tokens)
    print("注意力矩陣 (高數值代表關聯強)：\n", attention)
    strongest = np.unravel_index(np.argmax(attention, axis=None), attention.shape)
    print(f"最強關聯：{tokens[strongest[0]]} ↔ {tokens[strongest[1]]}")
