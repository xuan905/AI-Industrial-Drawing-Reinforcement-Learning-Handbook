"""
功能說明：
將工程圖說文字切分為語意單元（tokenization），辨識尺寸、公差、符號與零件詞彙。
這是 NLP 理解「工程語言」的第一步。

結果示意：
輸入： "零件A 的 孔 φ10 ±0.1"
輸出 tokens： ['零件A', '的', '孔', 'φ10', '±0.1']

劇情比喻：
李哥對 AI 說：「別一口氣吞整張圖面，要一段段地理解。」
AI 就像新學徒，第一次學會分辨「這是尺寸、那是符號」。
"""

import re

def engineering_tokenizer(text):
    pattern = r'[A-Za-z0-9±φ\.]+|[\u4e00-\u9fa5]+'
    tokens = re.findall(pattern, text)
    return tokens

if __name__ == "__main__":
    sample = "零件A 的 孔 φ10 ±0.1"
    print("輸入：", sample)
    print("分詞結果：", engineering_tokenizer(sample))
