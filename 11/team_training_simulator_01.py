"""
檔名: team_training_simulator_01.py
功能說明:
    模擬新團隊成員接受 AI 繪圖訓練，測試上手速度與學習曲線。
結果示意:
    輸入: 模擬新成員列表、任務集
    輸出: {'member':'Alice','training_time':3.5,'tasks_completed':5}
劇情比喻:
    李哥帶新人學習如何用 AI 輔助繪圖，從手把手教到自主操作。
"""

import random

def simulate_training(member, tasks):
    training_time = random.uniform(2.0, 5.0)  # 小時
    tasks_completed = random.randint(0, len(tasks))
    return {'member': member, 'training_time': training_time, 'tasks_completed': tasks_completed}

if __name__=='__main__':
    members = ['Alice','Bob']
    tasks = ['Draw Part A','Draw Part B','Draw Part C']
    for m in members:
        result = simulate_training(m, tasks)
        print(result)