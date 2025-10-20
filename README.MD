
# AI Industrial Drawing Reinforcement Learning Handbook

本專案為一套以強化學習與多模態 AI 技術為核心，應用於工業圖面（CAD / drawing）生成、檢驗與教學的範例與工具集。檔案以分章目錄方式組織，每個章節包含範例程式與說明。

## 專案目錄結構（摘要）

根目錄下以數字資料夾分章節，範例如下（實際檔案請參考 repo）:

- `1/` 到 `12/`：每個資料夾包含與該章節主題相關的 Python 範例檔案（例如 `ai_semantic_mapper_01.py`、`rl_agent_02.py` 等）。

部分重要檔案與用途：

- `requirements.txt`：第三方套件清單（未鎖定精確版本）。
- `README.MD`：本檔案。

範例子系統（摘錄）:

- 強化學習：`7/`（`rl_agent_02.py`、`rl_environment_01.py`、`training_loop_04.py`）
- 多模態/向量：`6/`（`clip_feature_extractor_01.py`、`embedding_fusion_03.py`）
- CAD / 2D->3D：`12/`（`cad_2d_to_3d_example.py`、`ai_2d_to_3d_pipeline_html.py`等）

## 偵測到的第三方套件（建議列在 `requirements.txt`）

根據程式碼掃描，本專案使用或可能需要的常見套件：

- numpy
- matplotlib
- networkx
- h5py
- cadquery
- pyvista
- trimesh
- meshio
- scipy
- pandas
- opencv-python
- torch
- tensorflow
- scikit-learn
- pytest
- pyyaml

注意：部分套件（例如 `cadquery`、`pyvista`、`trimesh`）在不同作業系統或 Python 版本中安裝方式與相依套件較為複雜。若要將專案部署於生產環境，建議針對每個主要環境鎖定版本並產生 `requirements.txt` 的版本號（例如使用 `pip freeze` 或 `pip-tools`）。

## 在 Windows / macOS 上建立 Python 環境（基本指引）

以下說明假設使用 Python 3.8+（建議使用 3.10 或更新穩定版本）。

Windows (PowerShell / cmd) 範例：

1. 安裝 Python：建議從官方安裝程式 https://www.python.org/downloads/ 下載並安裝。請勾選 "Add Python to PATH"。或使用 Windows 版的包管理 (例如 winget/choco)。

2. 建立虛擬環境：

	python -m venv .venv

3. 啟用虛擬環境（PowerShell）：

	.\.venv\Scripts\Activate.ps1

	或（cmd）：

	.\.venv\Scripts\activate.bat

macOS (zsh / bash) 範例：

1. 安裝 Python：建議使用 Homebrew 或官方安裝程式。

	brew install python

2. 建立虛擬環境：

	python3 -m venv .venv

3. 啟用虛擬環境：

	source .venv/bin/activate

4. （可選）使用 pyenv 管理多個 Python 版本：

	brew install pyenv
	pyenv install 3.10.12
	pyenv local 3.10.12

## 安裝套件

啟用虛擬環境後，於專案根目錄執行：

	pip install -r requirements.txt

若遇到二進位相依（例如 `pyvista`、`cadquery` 或某些需要 C/C++ 編譯器的套件），請確認已安裝下列工具：

- macOS：Xcode Command Line Tools (`xcode-select --install`)、Homebrew
- Windows：Visual Studio Build Tools（含 C++ 編譯工具）或 Windows Subsystem for Linux (WSL)

對於 GPU 加速（例如 PyTorch / TensorFlow）請依照官方文件選擇合適版本和安裝指令。

## 快速執行範例

1. 建立並啟用虛擬環境（見上文）。
2. 安裝 requirements：

	pip install -r requirements.txt

3. 範例：執行強化學習環境初始化（示例檔案位置）

	python 7/rl_environment_01.py

注意：多數檔案為模組或示例函式集合，並非完整可執行應用。可由 `if __name__ == "__main__":` 區塊或自訂 runner 呼叫你需要的功能。

## 開發建議與下一步

- 鎖定套件版本：將 `requirements.txt` 改為 `requirements.txt`（含版本）或使用 `pip-tools` 產生 `requirements.txt`。
- 測試：加入簡單的 pytest 測試以驗證 core 模組。已在 requirements 中加入 `pytest`。
- CI：新增 GitHub Actions 或其他 CI，於 PR 時自動跑測試與 linters。

## 聯絡與貢獻

歡迎提出 issue 或 PR，說明使用場景、錯誤或建議改善項目。

----

更新日期: 2025-10-20
