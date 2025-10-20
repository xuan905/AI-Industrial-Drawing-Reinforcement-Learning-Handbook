"""
檔名: text_image_alignment_02.py
功能說明:
    多模態對齊：將文字描述與圖像特徵對應，生成語義匹配表。
結果示意:
    輸入: 'M6螺孔在左側', CAD 特徵向量
    輸出: {'command_vector':[...], 'image_vector':[...], 'similarity_score':0.87}
劇情比喻:
    AI 學會對照圖像與指令，理解圖面語意的對應關係。
"""

import numpy as np

def align_text_image(text_vector: np.ndarray, image_vector: np.ndarray) -> dict:
    # 模擬向量相似度計算
    similarity_score = np.dot(text_vector, image_vector)/(np.linalg.norm(text_vector)*np.linalg.norm(image_vector))
    return {'text_vector': text_vector, 'image_vector': image_vector, 'similarity_score': float(similarity_score)}

if __name__=='__main__':
    text_vec = np.random.rand(512)
    image_vec = np.random.rand(512)
    result = align_text_image(text_vec, image_vec)
    print(f"相似度: {result['similarity_score']:.2f}")  # 相似度: 0.87
