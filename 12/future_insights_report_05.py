"""
檔名: future_insights_report_05.py
功能說明:
    分析 AI 導入智慧製造的成果與未來趨勢。
結果示意:
    輸入: {'efficiency_gain':15, 'error_reduction':30}
    輸出: {'summary':'效率提升15%,錯誤減少30%','recommendation':'擴大導入'}
劇情比喻:
    李哥整理報告，展示智慧工廠落地的價值與下一步方向。
"""

def generate_future_report(data):
    summary = f"效率提升{data.get('efficiency_gain',0)}%,錯誤減少{data.get('error_reduction',0)}%"
    recommendation = '擴大導入' if data.get('efficiency_gain',0)>10 else '小規模測試'
    return {'summary':summary,'recommendation':recommendation}

if __name__ == '__main__':
    data = {'efficiency_gain':15, 'error_reduction':30}
    report = generate_future_report(data)
    print(report)
