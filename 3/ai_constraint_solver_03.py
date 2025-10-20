"""
功能說明：
模擬幾何約束邏輯（平行、垂直、等長）。
以簡化公式檢查是否滿足工程設計約束條件。

結果示意：
輸入兩條線：
line1: (0,0)-(100,0)
line2: (0,0)-(0,50)
檢查結果：
垂直：True，平行：False

劇情比喻：
李哥說：「設計不是亂畫，要遵守幾何法則。」
AI學會「判斷對與錯」，進入工程邏輯思維。
"""

import numpy as np

def is_parallel(l1, l2):
    v1 = np.array([l1[2]-l1[0], l1[3]-l1[1]])
    v2 = np.array([l2[2]-l2[0], l2[3]-l2[1]])
    return abs(np.cross(v1, v2)) < 1e-5

def is_perpendicular(l1, l2):
    v1 = np.array([l1[2]-l1[0], l1[3]-l1[1]])
    v2 = np.array([l2[2]-l2[0], l2[3]-l2[1]])
    return abs(np.dot(v1, v2)) < 1e-5

if __name__ == "__main__":
    line1 = (0,0,100,0)
    line2 = (0,0,0,50)
    print("平行：", is_parallel(line1, line2))
    print("垂直：", is_perpendicular(line1, line2))
