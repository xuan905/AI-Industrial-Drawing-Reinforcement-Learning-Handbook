# --- filename: blueprint_parser_01.py ---
"""
檔名: blueprint_parser_01.py
功能說明:
將工程圖 DWG（或相似向量圖）解析為可讀取的幾何特徵（示意）。
本檔為高階概念展示：提供介面與輸出格式範例，實際 DWG 解析細節暫不展開。


結果示意:
假設輸入是一張建築平面圖，輸出（簡化）為：
{
"walls": [ {"id": "w1", "line": [(0,0),(5,0)]}, ...],
"doors": [ {"id": "d1", "point": (1,0)} ],
"rooms": [ {"id": "r1", "area": 12.5} ]
}


劇情比喻:
AI 第一次「看懂圖紙」——像一位實習生第一次拿到建築圖，開始用尺量出牆、門與房間。

高階示意函式：接受檔案路徑，回傳簡化幾何特徵字典。

"""


def parse_dwg_mock(dwg_path: str) -> dict:
    return {
"walls": [{"id": "w1", "line": [(0,0),(5,0)]}, {"id": "w2", "line": [(5,0),(5,3)]}],
"doors": [{"id": "d1", "point": (1,0)}],
"rooms": [{"id": "r1", "area": 15.0}]
}


if __name__ == "__main__":
    print(parse_dwg_mock("example.dwg"))