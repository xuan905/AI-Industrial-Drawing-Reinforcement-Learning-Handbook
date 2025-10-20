"""
檔名: ai_reward_learning_04.py
功能說明:
強化學習修正繪圖誤差，根據誤差給予獎懲。
結果示意:
輸入: 誤差 err = 0.5mm → 獎勵 r = -0.5
劇情比喻:
AI 透過錯誤學習進步——像畫圖學徒畫歪被指正，逐次修正更準確。
"""


def compute_reward(error_mm: float) -> float:
    return -abs(error_mm)


if __name__ == "__main__":
    print(compute_reward(0.5))