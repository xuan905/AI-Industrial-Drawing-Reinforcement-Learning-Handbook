"""
檔名: cost_benefit_analyzer_04.py
功能說明:
    計算導入 AI 的成本、效益與風險。
結果示意:
    輸入: 項目成本與預期效益
    輸出: {'ROI':1.25,'risk_level':'Medium'}
劇情比喻:
    李哥量化每個導入方案，判斷 ROI 與風險程度。
"""

def analyze_cost_benefit(cost, benefit, risk_factor):
    roi = benefit / cost
    if risk_factor > 0.7:
        risk = 'High'
    elif risk_factor > 0.4:
        risk = 'Medium'
    else:
        risk = 'Low'
    return {'ROI': roi, 'risk_level': risk}

if __name__=='__main__':
    result = analyze_cost_benefit(cost=10000, benefit=12500, risk_factor=0.5)
    print(result)
