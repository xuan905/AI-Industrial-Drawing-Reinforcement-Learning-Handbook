"""
檔名：dataset_quality_verifier_05.py
功能說明：
分析語料庫的完整度（missing rate）、一致性（constraint check）、
平衡性（各種類型比例），並生成統計報表。

劇情比喻：
李哥最後巡視圖書館，檢查每本書是否編號正確、是否有缺頁。
"""

import json
from collections import Counter

def verify_dataset_quality(corpus_path):
    total, missing_labels, inconsistent, type_counter = 0, 0, 0, Counter()

    with open(corpus_path, 'r', encoding='utf-8') as f:
        for line in f:
            total += 1
            data = json.loads(line)
            labels = data.get("annotations", [])
            if not labels:
                missing_labels += 1
                continue

            # 簡單一致性檢查
            for item in labels:
                if "type" not in item or "value" not in item:
                    inconsistent += 1
                else:
                    type_counter[item["type"]] += 1

    missing_rate = missing_labels / total if total else 0
    inconsistent_rate = inconsistent / total if total else 0
    balance = {k: round(v / sum(type_counter.values()), 2) for k, v in type_counter.items()}

    print("📊 工業語料庫品質報告")
    print(f"總樣本數：{total}")
    print(f"缺標註比例：{missing_rate:.2%}")
    print(f"格式不一致比例：{inconsistent_rate:.2%}")
    print("類型分佈：", balance)

# --- 示意結果 ---
# 📊 工業語料庫品質報告
# 總樣本數：120
# 缺標註比例：5.83%
# 格式不一致比例：2.50%
# 類型分佈：{'dimension': 0.45, 'hole': 0.30, 'surface': 0.25}
