"""
功能說明：
將抽取的線段轉為幾何拓撲圖，節點為特徵端點，邊為線段連結。
讓AI理解「哪些線構成同一個面」。

結果示意：
Nodes: [(0,0), (100,0), (0,50)]
Edges: [((0,0),(100,0)), ((0,0),(0,50))]

劇情比喻：
李哥說：「設計圖要連起來，邊界要能圍出形狀。」
AI學會「連線成面」，第一次理解形體的邏輯。
"""

import networkx as nx

def build_geometry_graph(lines):
    G = nx.Graph()
    for x1, y1, x2, y2 in lines:
        G.add_edge((x1,y1), (x2,y2))
    return G

if __name__ == "__main__":
    lines = [(0,0,100,0), (0,0,0,50)]
    G = build_geometry_graph(lines)
    print("節點：", list(G.nodes))
    print("邊：", list(G.edges))
