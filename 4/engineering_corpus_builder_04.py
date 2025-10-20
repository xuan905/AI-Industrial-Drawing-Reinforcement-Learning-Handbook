"""
檔名：engineering_corpus_builder_04.py
功能說明：
整合清理後的 CAD 檔與標註資料，建立「工業繪圖語料庫」（Engineering Corpus），
可匯出成訓練用 JSONL 或 HDF5 格式。

劇情比喻：
李哥打造了一座「AI 設計學院圖書館」，每張圖紙都成了 AI 的教材，
每個尺寸都蘊含智慧。
"""

import os
import json
import h5py
import numpy as np

def build_engineering_corpus(cad_folder, label_folder, output_path, fmt="jsonl"):
    """
    將 CAD 與標註資料合併，輸出為統一語料庫格式。
    支援 JSONL（文字訓練格式）與 HDF5（結構化資料格式）。
    """
    corpus = []
    for file in os.listdir(cad_folder):
        if not file.endswith('.dxf'):
            continue

        cad_path = os.path.join(cad_folder, file)
        label_path = os.path.join(label_folder, file.replace('.dxf', '.json'))

        if not os.path.exists(label_path):
            continue

        with open(label_path, 'r') as lf:
            labels = json.load(lf)

        entry = {
            "file": file,
            "geometry": cad_path,
            "annotations": labels
        }
        corpus.append(entry)

    if fmt == "jsonl":
        with open(output_path, 'w', encoding='utf-8') as out:
            for item in corpus:
                out.write(json.dumps(item, ensure_ascii=False) + "\n")
    elif fmt == "hdf5":
        with h5py.File(output_path, 'w') as h5f:
            for i, item in enumerate(corpus):
                h5f.create_dataset(str(i), data=np.string_(json.dumps(item, ensure_ascii=False)))

    print(f"✅ 工業語料庫已建立，共收錄 {len(corpus)} 筆 CAD 樣本。")

# --- 示意結果 ---
# ✅ 工業語料庫已建立，共收錄 120 筆 CAD 樣本。
# 輸出檔案：engineering_corpus.jsonl 或 engineering_corpus.h5
