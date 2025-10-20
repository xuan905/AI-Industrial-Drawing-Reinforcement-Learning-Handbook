"""
檔名: cad_data_versioning_02.py
功能說明:
    管理 CAD 圖紙版本與變更歷史，確保資料一致性。
結果示意:
    輸入: 修改記錄
    輸出: {'version':3,'changes':['Hole moved 5mm','Added fillet']}
劇情比喻:
    AI 幫助李哥記錄每次圖紙修改，避免版本混亂。
"""

version_history = []

def commit_change(changes):
    version = len(version_history) + 1
    version_history.append({'version':version, 'changes':changes})
    return version_history[-1]

if __name__=='__main__':
    commit1 = commit_change(['Hole moved 5mm'])
    commit2 = commit_change(['Added fillet'])
    print(version_history)