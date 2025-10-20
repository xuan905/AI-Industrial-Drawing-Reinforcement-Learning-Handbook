"""
檔名: prompt_template_designer_03.py
功能說明:
    設計多模態生成 Prompt，結合文字描述與圖面資訊，使 AI 可產生具體 CAD 幾何。
結果示意:
    輸入: '加一個M6螺孔在左側', CAD 上已有其他零件
    輸出: Prompt 字串: 'Draw M6 hole on left side, relative to existing parts'
劇情比喻:
    李哥教 AI如何寫“繪圖咒語”，以語言召喚精確的幾何。
"""

def generate_prompt(command_text:str, context_info:dict=None) -> str:
    prompt = f"{command_text}"
    if context_info:
        prompt += f", relative to {context_info.get('existing_parts','existing geometry')}"
    return prompt

if __name__=='__main__':
    cmd = '加一個M6螺孔在左側'
    context = {'existing_parts':'其他零件'}
    print(generate_prompt(cmd, context))  # Draw M6 hole on left side, relative to existing parts
