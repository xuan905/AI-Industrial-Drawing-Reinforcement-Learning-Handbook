"""
檔名: expert_feedback_parser_01.py
功能說明:
    將人類專家回饋解析為結構化信號，用於強化學習。
結果示意:
    輸入: '孔位置偏左，需要調整5mm'
    輸出: {'action':'adjust_hole','delta_x':5,'delta_y':0}
劇情比喻:
    李哥教 AI 理解標註、批註與尺寸修改的意圖。
"""

def parse_expert_feedback(feedback_text):
    if '偏左' in feedback_text:
        return {'action':'adjust_hole','delta_x':5,'delta_y':0}
    return {'action':'no_change'}

if __name__=='__main__':
    fb = '孔位置偏左，需要調整5mm'
    parsed = parse_expert_feedback(fb)
    print(parsed)  # {'action':'adjust_hole','delta_x':5,'delta_y':0}