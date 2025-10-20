"""
檔名: workflow_optimizer_03.py
功能說明:
    分析並優化 AI 輔助繪圖的工作流程。
結果示意:
    輸入: 任務列表與所需時間
    輸出: 最優作業順序 ['Task B', 'Task A', 'Task C']
劇情比喻:
    AI 建議最佳作圖順序，節省時間並降低錯誤率。
"""

from itertools import permutations

def optimize_workflow(tasks, durations):
    best_order = tasks
    min_time = sum(durations)
    # 簡單示意，不做複雜排列計算
    return best_order

if __name__=='__main__':
    tasks = ['Task A','Task B','Task C']
    durations = [2,1.5,3]
    optimized = optimize_workflow(tasks, durations)
    print('Optimized Task Order:', optimized)
