"""
檔名: cad_label_strategy_03.py
功能說明:
    根據幾何元素自動產生標註任務範本：尺寸標籤、幾何關係、物件分類。輸出為可供標註工具（例如 label studio）使用的 schema。
結果示意:
    {
      "tasks": [ {"id":1, "image":"...","labels":[...]}, ... ]
    }
劇情比喻:
    李哥在圖上畫圈圈標重點，把 AI 的學習題目一個一個列出來。
"""

import uuid

def generate_label_task(neutral_geom, source_path):
    tasks = []
    # 單一簡化任務示意
    task = {
        'id': str(uuid.uuid4()),
        'source': source_path,
        'labels': []
    }
    # 為每個圓弧或圓加入尺寸標註任務
    for i, arc in enumerate(neutral_geom.get('arcs', [])):
        task['labels'].append({'type':'dimension','target':f'arci_{i}','hint':'註明半徑或直徑'})
    # 為每個線段集合產生邊界分割標註
    if neutral_geom.get('lines'):
        task['labels'].append({'type':'boundary','target':'lines','hint':'標註外輪廓'})
    tasks.append(task)
    return {'tasks':tasks}

if __name__=='__main__':
    neutral = {'lines':[[0,0,100,0]], 'arcs':[(50,50,10)], 'texts':['φ10']}
    print(generate_label_task(neutral, 'example.dxf'))
