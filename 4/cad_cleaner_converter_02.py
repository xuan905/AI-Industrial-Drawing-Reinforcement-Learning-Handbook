"""
檔名: cad_cleaner_converter_02.py
功能說明:
    將不同 CAD 格式轉為簡化中性 JSON 幾何結構（線段、圓弧、文字），並移除重複或零長度元素。
結果示意:
    {
      "lines":[[x1,y1,x2,y2],...],
      "arcs":[[cx,cy,r],...],
      "texts":["φ10","L=50"]
    }
劇情比喻:
    李哥像工匠去除雜訊，把圖紙打磨成 AI 能讀懂的版型。
"""

import math

def to_neutral_geometry(mock_cad):
    # mock_cad: list of primitives from various parsers
    lines = []
    arcs = []
    texts = []
    seen = set()
    for prim in mock_cad:
        if prim['type']=='line':
            key = tuple(prim['coords'])
            if key not in seen and math.hypot(prim['coords'][2]-prim['coords'][0], prim['coords'][3]-prim['coords'][1])>1e-6:
                lines.append(prim['coords']); seen.add(key)
        elif prim['type']=='arc':
            arcs.append((prim['cx'], prim['cy'], prim['r']))
        elif prim['type']=='text':
            texts.append(prim['text'])
    return {'lines':lines, 'arcs':arcs, 'texts':texts}

if __name__=='__main__':
    mock = [
        {'type':'line','coords':[0,0,100,0]},
        {'type':'line','coords':[0,0,0,50]},
        {'type':'arc','cx':50,'cy':50,'r':10},
        {'type':'text','text':'φ10'}
    ]
    print(to_neutral_geometry(mock))
