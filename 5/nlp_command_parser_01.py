"""
檔名: nlp_command_parser_01.py
功能說明:
    將自然語言繪圖指令解析成結構化動作樹，便於後續生成 CAD 操作。
結果示意:
    輸入: "在左側加一個M6螺孔"
    輸出: {'action':'add_hole', 'position':'left', 'size':'M6'}
劇情比喻:
    李哥教 AI 聽懂每一句口令，像徒弟理解師傅指令。
"""

import re

def parse_command(command: str) -> dict:
    result = {}
    if '螺孔' in command:
        result['action'] = 'add_hole'
        pos_match = re.search(r'左側|右側|上方|下方', command)
        if pos_match:
            result['position'] = pos_match.group()
        size_match = re.search(r'M\d+', command)
        if size_match:
            result['size'] = size_match.group()
    return result

if __name__=='__main__':
    cmd = "在左側加一個M6螺孔"
    print(parse_command(cmd))  # {'action': 'add_hole', 'position': '左側', 'size': 'M6'}