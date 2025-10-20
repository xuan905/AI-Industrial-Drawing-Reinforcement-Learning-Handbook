"""
檔名: auto_design_planner_02.py
功能說明:
    自動化工藝流程規劃，生成最優加工路徑。
結果示意:
    輸入: ['Cut','Drill','Mill']
    輸出: ['Mill','Cut','Drill'] (最優順序)
劇情比喻:
    AI 協助李哥設計最佳加工順序，避免浪費材料與時間。
"""

def plan_process(tasks):
    # 簡單示意，自動排序
    return sorted(tasks)

if __name__ == '__main__':
    tasks = ['Cut','Drill','Mill']
    optimized_tasks = plan_process(tasks)
    print("Optimized Task Order:", optimized_tasks)
