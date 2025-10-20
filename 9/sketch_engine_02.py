"""
檔名: sketch_engine_02.py
功能說明:
    根據解析結果生成 2D 草圖指令。
結果示意:
    輸入: {'action':'add_hole','type':'M6','position':[10,5]}
    輸出: 草圖命令列表，例如: ['draw_circle x=10 y=5 r=3']
劇情比喻:
    AI 開始在畫布上描出初步線條和形狀。
"""

def generate_sketch(parsed_command):
    if parsed_command['action'] == 'add_hole':
        x,y = parsed_command['position']
        radius = 3  # M6 半徑假設
        return [f'draw_circle x={x} y={y} r={radius}']
    return []

if __name__=='__main__':
    cmd = {'action':'add_hole','type':'M6','position':[10,5]}
    sketch_cmds = generate_sketch(cmd)
    print(sketch_cmds)  # ['draw_circle x=10 y=5 r=3']
