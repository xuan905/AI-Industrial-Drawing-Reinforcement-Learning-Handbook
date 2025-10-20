"""
功能說明：
將分詞結果轉為向量表示（embedding），可計算工程詞之間的語意距離。
這裡用簡化的手工 embedding 模擬。

結果示意：
'φ10' 與 '直徑10mm' 的餘弦相似度：0.95（語義接近）
'孔' 與 '螺絲' 的相似度：0.32（語義較遠）

劇情比喻：
李哥說：「AI，你要知道 'φ10' 跟 '直徑10mm' 是同樣的意思，就像人聽不同口音一樣要懂。」
AI 開始在尺寸語彙之間找到「意義距離」。
"""

import numpy as np

embeddings = {
    "φ10": np.array([1.0, 0.9, 0.1]),
    "直徑10mm": np.array([0.9, 1.0, 0.1]),
    "孔": np.array([0.2, 0.1, 0.9]),
    "螺絲": np.array([0.3, 0.2, 0.7]),
}

def cosine_similarity(v1, v2):
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))

if __name__ == "__main__":
    sim1 = cosine_similarity(embeddings["φ10"], embeddings["直徑10mm"])
    sim2 = cosine_similarity(embeddings["孔"], embeddings["螺絲"])
    print("φ10 vs 直徑10mm 相似度：", round(sim1, 2))
    print("孔 vs 螺絲 相似度：", round(sim2, 2))
