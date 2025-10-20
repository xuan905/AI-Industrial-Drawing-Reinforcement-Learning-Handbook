"""
功能說明：
解析2D工程圖的線段、圓弧與標註特徵。
透過簡化的影像座標輸入，抽取出幾何特徵集合，作為後續3D重建的基礎。

結果示意：
輸入：2D線段清單
輸出：分類特徵
{
  "lines": [(0,0,100,0), (0,0,0,50)],
  "arcs":  [(50,50,10)],
  "annotations": ["φ10", "L=50"]
}

劇情比喻：
李哥指著圖面：「這條是邊界，那個圓是孔，尺寸要記起來。」
AI第一次「看見線條」，學會從雜亂的圖中辨認出形狀。
"""

def extract_features(data):
    lines = [d for d in data if d["type"] == "line"]
    arcs = [d for d in data if d["type"] == "arc"]
    annotations = [d["text"] for d in data if d["type"] == "text"]
    return {
        "lines": [(l["x1"], l["y1"], l["x2"], l["y2"]) for l in lines],
        "arcs": [(a["cx"], a["cy"], a["r"]) for a in arcs],
        "annotations": annotations
    }

if __name__ == "__main__":
    mock_data = [
        {"type": "line", "x1":0, "y1":0, "x2":100, "y2":0},
        {"type": "line", "x1":0, "y1":0, "x2":0, "y2":50},
        {"type": "arc", "cx":50, "cy":50, "r":10},
        {"type": "text", "text":"φ10"},
        {"type": "text", "text":"L=50"},
    ]
    print(extract_features(mock_data))
