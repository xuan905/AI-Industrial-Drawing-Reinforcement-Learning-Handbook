"""
功能說明：
驗證3D模型的2D投影是否與原始圖面一致。
這裡以Z軸正投影簡化對比，模擬AI的「自我檢查」過程。

結果示意：
原始2D線段：
[(0,0,100,0), (0,0,0,50)]
重建後投影：
[(0,0,100,0), (0,0,0,50)]
一致：True

劇情比喻：
李哥說：「要成為設計師，得自己驗圖。」
AI學會了檢查自己的推理，確認「理解正確」。
"""

def verify_projection(original_lines, reconstructed_lines):
    return set(original_lines) == set(reconstructed_lines)

if __name__ == "__main__":
    orig = [(0,0,100,0), (0,0,0,50)]
    recon = [(0,0,100,0), (0,0,0,50)]
    print("驗證結果：", verify_projection(orig, recon))
