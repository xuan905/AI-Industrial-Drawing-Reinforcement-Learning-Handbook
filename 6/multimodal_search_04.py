"""
檔名: multimodal_search_04.py
功能說明:
    利用多模態嵌入進行圖面檢索與相似度比對。
結果示意:
    輸入: 文字描述 'M6螺孔在左側', 多個 CAD 特徵向量
    輸出: 返回最相似 CAD ID 與相似度分數
劇情比喻:
    AI 可以根據文字搜尋相似圖形，像圖書館查找教材。
"""

import numpy as np

def search_similar_cad(query_vector: np.ndarray, cad_vectors: dict) -> dict:
    # cad_vectors: {id: vector}
    best_id = None
    best_score = -1
    for cid, vec in cad_vectors.items():
        score = np.dot(query_vector, vec)/(np.linalg.norm(query_vector)*np.linalg.norm(vec))
        if score > best_score:
            best_score = score
            best_id = cid
    return {'best_match_id': best_id, 'similarity_score': float(best_score)}

if __name__=='__main__':
    query_vec = np.random.rand(512)
    cad_db = {'part1': np.random.rand(512), 'part2': np.random.rand(512)}
    result = search_similar_cad(query_vec, cad_db)
    print(result)  # {'best_match_id': 'part2', 'similarity_score': 0.89}
