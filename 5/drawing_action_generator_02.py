"""
檔名: drawing_action_generator_02.py
功能說明:
    將解析後的自然語言指令轉換為具體 CAD 繪圖動作，例如新增線條、孔洞或標註。
結果示意:
    輸入: {'action':'add_hole','position':'左側','size':'M6'}
    輸出: CAD 動作列表: [{'type':'hole','coords':[x1,y1],'diameter':'M6'}]
劇情比喻:
    李哥示範「說一句，畫一筆」，AI 開始依口令完成圖形操作。
"""

def generate_cad_actions(parsed_command: dict) -> list:
    actions = []
    if parsed_command.get('action') == 'add_hole':
        pos = parsed_command.get('position', 'center')
        size = parsed_command.get('size', 'M6')
        # 模擬位置轉換座標
        coords = {'左側':[0,50],'右側':[100,50],'上方':[50,100],'下方':[50,0],'center':[50,50]}
        action = {
            'type':'hole',
            'coords': coords.get(pos, [50,50]),
            'diameter': size
        }
        actions.append(action)
    return actions

if __name__=='__main__':
    parsed = {'action':'add_hole','position':'左側','size':'M6'}
    print(generate_cad_actions(parsed))  # [{'type':'hole','coords':[0,50],'diameter':'M6'}]
