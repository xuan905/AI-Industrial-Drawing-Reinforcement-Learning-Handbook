"""
檔名: collaborative_training_05.py
功能說明:
    協同訓練 NLP、Sketch Engine 與 CAD API 系統，提高生成精準度。
結果示意:
    每回合輸出: 指令、草圖命令、CAD 執行結果、驗證結果
劇情比喻:
    AI 不再單打獨鬥，而是與各模組合作默契地生成高品質零件圖。
"""

from nlp_command_parser_01 import parse_command
from sketch_engine_02 import generate_sketch
from cad_api_interface_03 import execute_cad_commands
from verification_module_04 import verify_drawing

commands = [
    '在左側加一個M6螺孔',
    '右側挖一個孔徑5的圓',
]

for cmd_text in commands:
    parsed = parse_command(cmd_text)
    sketch_cmds = generate_sketch(parsed)
    cad_results = execute_cad_commands(sketch_cmds)
    verification = verify_drawing(cad_results)
    print(f'Command: {cmd_text}')
    print(f'Parsed: {parsed}')
    print(f'Sketch commands: {sketch_cmds}')
    print(f'CAD results: {cad_results}')
    print(f'Verification: {verification}')
    print('---')
