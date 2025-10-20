"""
檔名: evaluation_metrics_04.py
功能說明:
    評估生成圖形與專家標準差異，提供量化指標。
結果示意:
    輸入: AI 生成模型、專家標準模型
    輸出: {'accuracy':0.95, 'issues':[]} 
劇情比喻:
    李哥檢視 AI 成品，AI 量化改進空間。
"""

def evaluate_model(ai_model, expert_model):
    # 簡化示例: 若調整過則 accuracy 較高
    accuracy = 0.95 if ai_model.get('adjusted', False) else 0.85
    issues = [] if accuracy > 0.9 else ['Minor misalignment']
    return {'accuracy': accuracy, 'issues': issues}

if __name__=='__main__':
    ai_model = {'shapes':['draw_circle x=10 y=5 r=3'], 'adjusted':True}
    expert_model = {'shapes':['draw_circle x=10 y=5 r=3']}
    metrics = evaluate_model(ai_model, expert_model)
    print(metrics)  # {'accuracy':0.95, 'issues':[]}
