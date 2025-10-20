"""
檔名: organizational_impact_report_05.py
功能說明:
    自動生成組織轉型報告，展示 AI 導入成果與效益。
結果示意:
    輸入: 導入數據與評估結果
    輸出: {'summary':'AI導入提升效率15%','recommendation':'擴大使用'}
劇情比喻:
    AI 協助李哥整理資料與圖表，呈現給管理層，說明改變的價值。
"""

def generate_report(data):
    summary = f"AI導入提升效率{data.get('efficiency_gain',0)}%"
    recommendation = '擴大使用' if data.get('efficiency_gain',0)>10 else '小規模測試'
    return {'summary':summary,'recommendation':recommendation}

if __name__=='__main__':
    data = {'efficiency_gain':15}
    report = generate_report(data)
    print(report)
