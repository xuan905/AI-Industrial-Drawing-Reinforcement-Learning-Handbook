"""
檔名: ai_text2cad_generator_03.py
功能說明:
將語音或文字指令轉為 CAD 繪圖命令。
結果示意:
輸入: "畫一扇寬900mm 高2100mm的門在牆W1"
輸出: [{"cmd":"create_rectangle","width":900,"height":2100,"layer":"doors"}]
劇情比喻:
李哥說話，AI 開始畫圖——就像設計助理根據語音指令立即在圖紙上動筆。
"""


def instruction_to_commands(instr: str) -> list:
    if "門" in instr:
        return [{"cmd": "create_rectangle", "width":900, "height":2100, "layer":"doors"}]
       


if __name__ == "__main__":
    print(instruction_to_commands("畫一扇門，寬900mm，高2100mm"))