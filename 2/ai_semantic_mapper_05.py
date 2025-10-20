"""
功能說明：
結合語言與圖像描述，模擬「多模態語義對應」（text-image mapping）。
AI 能將圖像中區域與文字描述配對。

結果示意：
描述：「左上孔 φ10 ±0.1」 → 對應圖中區域 (x=20, y=30, w=15, h=15)

劇情比喻：
李哥指著圖面：「AI，看這裡的孔，要能說出它的尺寸。」
AI 終於能「看懂又說懂」圖與文字對應。
"""

# 模擬多模態對應資料
image_regions = {
    "region_1": {"desc": "左上孔", "x": 20, "y": 30, "w": 15, "h": 15},
    "region_2": {"desc": "右下孔", "x": 80, "y": 90, "w": 12, "h": 12},
}

text_descriptions = ["左上孔 φ10 ±0.1", "右下孔 φ5 ±0.05"]

def match_regions(texts, regions):
    matches = {}
    for t in texts:
        for key, r in regions.items():
            if r["desc"] in t:
                matches[t] = r
    return matches

if __name__ == "__main__":
    matched = match_regions(text_descriptions, image_regions)
    for t, r in matched.items():
        print(f"描述：「{t}」 → 對應座標 {r}")
