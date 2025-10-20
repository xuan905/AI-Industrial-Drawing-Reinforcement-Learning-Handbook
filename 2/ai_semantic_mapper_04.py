"""
功能說明：
建立「工程語義樹」(Engineering Semantic Tree)，
把語義層次組織成零件 → 特徵 → 尺寸 → 公差。

結果示意：
零件A
 ├─ 孔1：φ10 ±0.1
 └─ 孔2：φ5 ±0.05

劇情比喻：
李哥說：「設計圖像樹一樣，主幹是零件，枝葉是孔與尺寸。」
AI 學會把分散的詞語組織成「結構」。
"""

class Node:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, child):
        self.children.append(child)

    def show(self, level=0):
        print(" " * level * 2 + self.name)
        for c in self.children:
            c.show(level + 1)

if __name__ == "__main__":
    part = Node("零件A")
    hole1 = Node("孔1：φ10 ±0.1")
    hole2 = Node("孔2：φ5 ±0.05")
    part.add(hole1)
    part.add(hole2)
    part.show()
