# 安装指南

## 快速开始

### Windows
1. 双击运行 `install.bat`
2. 按照提示完成安装
3. 使用: `python tennis_editor.py your_video.mp4`

### Linux/macOS
1. 运行安装脚本:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```
2. 使用便捷命令: `./tennis_editor your_video.mp4`

### 验证安装
```bash
python setup.py
```

## 详细安装步骤

### 1. 系统需求
- **Python 3.12.x** (推荐，MediaPipe兼容性最佳)
- 至少4GB RAM (处理大型视频文件)
- 支持的操作系统:
  - Windows 10/11
  - macOS 10.15+
  - Ubuntu 18.04+

### 2. Python版本检查
```bash
python --version
```

如果版本不是3.12.x，建议安装Python 3.12:
- **Windows**: https://www.python.org/downloads/
- **macOS**: `brew install python@3.12`
- **Ubuntu**: `sudo apt install python3.12`

### 3. 获取代码
```bash
git clone <repository-url>
cd tennis-video-editor
```

### 4. 安装依赖

#### 自动安装 (推荐)
- **Windows**: `install.bat`
- **Linux/macOS**: `./install.sh`

#### 手动安装
```bash
pip install -r requirements.txt
```

### 5. 验证安装
```bash
python setup.py
```

## 依赖包说明

| 包名 | 版本 | 用途 |
|------|------|------|
| opencv-python | 4.8+ | 视频处理和图像分析 |
| mediapipe | 0.10+ | 人体姿态检测 |
| numpy | 1.24+ | 数值计算 |
| librosa | 0.10+ | 音频分析 |
| moviepy | 2.0+ | 视频文件处理 |
| lxml | 4.9+ | XML处理(MLT文件生成) |
| scipy | 1.11+ | 科学计算 |
| matplotlib | 3.7+ | 数据可视化 |
| pydub | 0.25+ | 音频处理 |

## 常见问题

### MediaPipe安装失败
```bash
# 可能的解决方案
pip install --upgrade pip
pip install mediapipe --no-cache-dir

# 或使用特定版本
pip install mediapipe==0.10.14
```

### OpenCV相关错误
```bash
# 卸载并重新安装
pip uninstall opencv-python opencv-contrib-python
pip install opencv-python
```

### Linux额外依赖
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3-dev build-essential
sudo apt install libgl1-mesa-glx libglib2.0-0

# CentOS/RHEL
sudo yum groupinstall "Development Tools"
sudo yum install python3-devel
```

### macOS额外依赖
```bash
# 安装Xcode命令行工具
xcode-select --install

# 使用Homebrew
brew install ffmpeg
```

### 内存不足
- 处理大型视频文件时可能需要16GB+ RAM
- 可以通过降低视频分辨率或分段处理解决

### 性能优化
- 使用SSD存储以提高I/O性能
- 确保GPU驱动程序是最新的
- 关闭不必要的后台程序

## 升级指南

### 更新代码
```bash
git pull origin main
```

### 更新依赖
```bash
pip install -r requirements.txt --upgrade
```

### 验证更新
```bash
python setup.py
```

## 卸载

### Windows
```cmd
pip uninstall -r requirements.txt -y
```

### Linux/macOS
```bash
pip uninstall -r requirements.txt -y
rm -f tennis_editor  # 删除便捷脚本
```

## 支持

如果遇到问题，请:
1. 运行 `python setup.py` 检查环境
2. 查看 [FAQ](README.md#常见问题)
3. 提交Issue到GitHub仓库