"""
檔名: ai_semantic_mapper_02.py
功能說明:
NLP 將尺寸描述轉換為 CAD 可用參數。
結果示意:
輸入: "窗台寬度 1200mm，高 900mm，公差 ±2mm"
輸出: {"width":1200, "height":900, "tolerance":2}
劇情比喻:
李哥教 AI 理解「尺寸語言」，像老師教學生從口訣讀出數值與單位。
"""


import re


def text_to_params(text: str) -> dict:
    nums = re.findall(r"(\\d+(?:\\.\\d+)?)\\s*(mm|cm|m)?", text)
    keys = ["width", "height", "tolerance"]
    result = {}
    for i, (val, unit) in enumerate(nums[:3]):
        v = float(val)
        if unit == "cm": v *= 10
        elif unit == "m": v *= 1000
        result[keys[i]] = v
    return result



if __name__ == "__main__":
    print(text_to_params("窗台寬度120cm 高90cm 公差±2mm"))