# 網球影片自動剪輯工具

自動分析網球影片，偵測打球片段並生成 Shotcut 專案檔。

## 功能特點

- 使用 MediaPipe 偵測揮拍動作
- 音訊分析輔助判斷擊球時刻
- 自動過濾非打球片段（撿球、休息等）
- 直接輸出 Shotcut MLT 專案檔
- 支援背部視角拍攝的影片

## 系統需求

### 必須預先安裝
- **Python 3.12.x** (推薦版本，MediaPipe相容性最佳)
- 至少 4GB RAM
- 支援的作業系統：Windows 10/11、macOS 10.15+、Ubuntu 18.04+

### Python 安裝方法

#### Windows
1. 前往 https://www.python.org/downloads/
2. 下載 Python 3.12.x 版本
3. 安裝時**務必勾選** "Add Python to PATH"

#### macOS
```bash
# 使用 Homebrew (推薦)
brew install python@3.12

# 或從官網下載安裝包
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.12 python3.12-pip python3.12-venv
```

## 快速安裝

### 自動安裝 (推薦)
- **Windows**: 雙擊執行 `install.bat`
- **Linux/macOS**: `chmod +x install.sh && ./install.sh`

### 手動安裝
```bash
# 1. 確認Python版本
python --version

# 2. 安裝依賴
pip install -r requirements.txt

# 3. 驗證安裝
python setup.py
```

## 使用方式

基本用法（輸出檔案自動命名）：
```bash
python tennis_editor.py 20250712_064706.mp4
# 會生成: 20250712_064706.mlt 和 20250712_064706_segments.json
```

自訂輸出檔名：
```bash
python tennis_editor.py your_video.mp4 -o custom_name.mlt --min-duration 5.0
```

參數說明：
- `input`: 輸入影片路徑
- `-o, --output`: 輸出 MLT 檔案路徑（預設：與輸入檔案同名但副檔名為.mlt）
- `--min-duration`: 最短片段長度，秒（預設: 5.0）

## 輸出檔案

1. `output.mlt` - Shotcut 專案檔，可直接在 Shotcut 開啟
2. `output_segments.json` - 片段時間資訊，方便進一步處理

## 調整參數

編輯 `config.py` 檔案可調整偵測參數：

- `SWING_MOVEMENT_THRESHOLD`: 揮拍動作靈敏度
- `AUDIO_PEAK_THRESHOLD_FACTOR`: 擊球聲偵測靈敏度
- `SEGMENT_GAP_THRESHOLD`: 片段分割間隔
- `MIN_SEGMENT_DURATION`: 最短保留片段長度

## 工作原理

1. **姿態分析**：使用 MediaPipe Pose 追蹤身體關鍵點，特別是手腕移動
2. **音訊分析**：偵測音訊峰值找出擊球聲
3. **事件合併**：將視覺和音訊事件結合，判斷有效打球片段
4. **片段生成**：根據事件密度切割出連續的打球片段
5. **MLT 輸出**：生成 Shotcut 可讀的專案檔

## 限制與建議

- 最佳拍攝角度：平行背部視角
- 建議影片解析度：1080p 以上
- 音訊品質會影響偵測準確度
- 首次分析可能需要調整參數以適應您的拍攝環境

## 常見問題

### Python版本相關

**Q: 為什麼一定要用Python 3.12.x？**  
A: MediaPipe在Python 3.13可能有相容性問題，3.11以下版本部分功能可能不穩定。

**Q: 如何檢查我的Python版本？**
```bash
python --version
# 或
python3 --version
```

**Q: 我有多個Python版本怎麼辦？**
```bash
# Windows
py -3.12 tennis_editor.py your_video.mp4

# Linux/macOS  
python3.12 tennis_editor.py your_video.mp4
```

### 安裝問題

**Q: MediaPipe安裝失敗**
```bash
# 嘗試清除快取重新安裝
pip install --upgrade pip
pip install mediapipe --no-cache-dir
```

**Q: "command not found" 或找不到python**  
A: Python沒有正確安裝到系統PATH，重新安裝Python並勾選"Add to PATH"

**Q: Linux下需要額外套件**
```bash
sudo apt install python3-dev build-essential libgl1-mesa-glx
```

### 效能問題

**Q: 處理速度很慢**  
A: 大型影片檔案需要較長時間，建議：
- 使用SSD儲存
- 關閉其他程式釋放記憶體
- 考慮降低影片解析度

**Q: 記憶體不足**  
A: 處理大型影片需要8GB+記憶體，可以嘗試分段處理或使用較小的測試影片

### 使用問題

**Q: 沒有偵測到任何片段**  
A: 嘗試調整 `config.py` 中的參數：
- 降低 `SWING_MOVEMENT_THRESHOLD`
- 降低 `AUDIO_PEAK_THRESHOLD_FACTOR`
- 減少 `MIN_SEGMENT_DURATION`

**Q: 支援哪些影片格式？**  
A: 支援常見格式：MP4, AVI, MOV, MKV等

如遇其他問題，請查看 [INSTALL.md](INSTALL.md) 或提交Issue。