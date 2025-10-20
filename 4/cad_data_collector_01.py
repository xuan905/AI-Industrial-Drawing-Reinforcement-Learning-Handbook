"""
檔名: cad_data_collector_01.py
功能說明:
    掃描資料夾中的 DWG / DXF / STEP 檔，建立索引清單（檔名、大小、最後修改時間、簡易層數估計）。
結果示意:
    [
      {"path":"/data/a.dxf","size":12456,"mtime":"2025-10-01","layers":5},
      ...
    ]
劇情比喻:
    李哥像考古學家般從資料礦坑挖出圖紙，AI 開始累積原始素材庫。
"""

import os
import json
from datetime import datetime

EXTS = ['.dxf', '.dwg', '.step', '.stp']

def collect_cad_index(root_dir):
    index = []
    for dirpath, dirs, files in os.walk(root_dir):
        for f in files:
            if os.path.splitext(f)[1].lower() in EXTS:
                p = os.path.join(dirpath, f)
                stat = os.stat(p)
                index.append({
                    'path': p,
                    'size': stat.st_size,
                    'mtime': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                    'layers': None  # placeholder: layer count requires parser
                })
    return index

if __name__ == '__main__':
    # 模擬掃描當前資料夾
    idx = collect_cad_index('.')
    print(json.dumps(idx, indent=2, ensure_ascii=False))
