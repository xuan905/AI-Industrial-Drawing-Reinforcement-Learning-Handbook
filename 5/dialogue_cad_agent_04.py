"""
檔名: dialogue_cad_agent_04.py
功能說明:
    對話式 CAD 助理，能理解連續指令與上下文修改圖面，支持簡單對話式互動。
結果示意:
    使用者對話: ['加M6螺孔','移到右側']
    AI 解析並生成: [{'action':'add_hole','position':'左側','size':'M6'}, {'action':'move','target':'hole_1','position':'右側'}]
劇情比喻:
    李哥與 AI 對話互動，每句話都能修改圖面，像師徒邊說邊做。
"""

class DialogueCADAgent:
    def __init__(self):
        self.context = []  # 保存歷史動作

    def parse_user_input(self, user_command:str) -> dict:
        # 簡單解析指令
        from nlp_command_parser_01 import parse_command
        return parse_command(user_command)

    def execute_command(self, command:str):
        parsed = self.parse_user_input(command)
        # 存入上下文
        self.context.append(parsed)
        return parsed

if __name__=='__main__':
    agent = DialogueCADAgent()
    commands = ['加M6螺孔','移到右側']
    for cmd in commands:
        result = agent.execute_command(cmd)
        print(result)
