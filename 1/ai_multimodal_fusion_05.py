"""
檔名: ai_multimodal_fusion_05.py
功能說明:
融合語言與圖像特徵，建立多模態理解。
結果示意:
輸入: vec_img = [0.1,0.2,0.3], vec_txt = [0.9,0.8]
輸出: fused = [0.1,0.2,0.3,0.9,0.8]
劇情比喻:
AI 開始理解「形狀的語意」，像學生同時看圖與聽解說，融合成完整概念。
"""


def fuse_features(img_feat: list, txt_feat: list) -> list:
    return img_feat + txt_feat


if __name__ == "__main__":
    print(fuse_features([0.1,0.2,0.3],[0.9,0.8]))