"""
檔名: nlp_command_parser_01.py
功能說明:
    將自然語言指令解析為結構化行動參數。
結果示意:
    輸入: '在左側加一個M6螺孔'
    輸出: {'action':'add_hole','type':'M6','position':[10,5]}
劇情比喻:
    李哥教 AI 讀懂語言，把語句轉換成可執行的座標與指令。
"""

def parse_command(command_text):
    # 簡化範例解析
    if 'M6' in command_text and '左側' in command_text:
        return {'action':'add_hole','type':'M6','position':[10,5]}
    return {'action':'unknown'}

if __name__=='__main__':
    cmd = '在左側加一個M6螺孔'
    result = parse_command(cmd)
    print(result)  # {'action':'add_hole','type':'M6','position':[10,5]}