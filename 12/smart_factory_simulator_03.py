"""
檔名: smart_factory_simulator_03.py
功能說明:
    模擬智慧工廠運行，測試 AI 指令對產線影響。
結果示意:
    輸入: 指令集 ['Start Machine','Load Material','Run AI Path']
    輸出: {'Efficiency': 92%, 'Errors': 1}
劇情比喻:
    李哥模擬整條產線，觀察 AI 下指令後的運作效率。
"""

import random

def simulate_factory(commands):
    efficiency = random.randint(85, 98)
    errors = random.randint(0,3)
    return {'Efficiency': f'{efficiency}%', 'Errors': errors}

if __name__ == '__main__':
    commands = ['Start Machine','Load Material','Run AI Path']
    result = simulate_factory(commands)
    print(result)
