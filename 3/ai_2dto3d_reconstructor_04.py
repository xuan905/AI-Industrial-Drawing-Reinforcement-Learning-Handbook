"""
功能說明：
根據2D關係圖與線段位置，模擬3D點雲生成（簡化為Z軸投影外推）。
這是2D轉3D AI推理的入門概念。

結果示意：
輸入：
[(0,0), (100,0), (0,50)]
輸出：
3D點雲：
[(0,0,0), (100,0,0), (0,50,50)]

劇情比喻：
李哥說：「在心裡把線抬高，看它的深度。」
AI開始「立體想像」，2D世界第一次有了深度感。
"""

def reconstruct_3d(points2d):
    points3d = [(x, y, y) for x, y in points2d]
    return points3d

if __name__ == "__main__":
    pts = [(0,0), (100,0), (0,50)]
    print("2D點：", pts)
    print("3D重建：", reconstruct_3d(pts))
