#!/bin/bash

echo "===================================="
echo "网球影片自动剪辑工具 - Linux/macOS安装脚本"
echo "===================================="

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查Python版本
echo "正在检查Python版本..."

# 尝试不同的Python命令
PYTHON_CMD=""
for cmd in python3.12 python3 python; do
    if command -v $cmd &> /dev/null; then
        PYTHON_VERSION=$($cmd --version 2>&1 | cut -d' ' -f2)
        echo "找到 $cmd: $PYTHON_VERSION"
        PYTHON_CMD=$cmd
        break
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo -e "${RED}错误: 未找到Python！请先安装Python 3.12.x${NC}"
    echo "Ubuntu/Debian: sudo apt install python3.12 python3.12-pip"
    echo "macOS: brew install python@3.12"
    exit 1
fi

echo -e "${GREEN}使用Python命令: $PYTHON_CMD${NC}"
echo -e "${GREEN}Python版本: $PYTHON_VERSION${NC}"

# 检查是否为推荐版本
if [[ ! $PYTHON_VERSION == 3.12* ]]; then
    echo -e "${YELLOW}警告: 推荐使用Python 3.12.x以确保MediaPipe兼容性${NC}"
    echo -e "${YELLOW}当前版本可能导致依赖安装失败${NC}"
    read -p "是否继续安装? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo
echo "正在安装Python依赖包..."
echo "===================================="

# 升级pip
echo "升级pip..."
$PYTHON_CMD -m pip install --upgrade pip

# 安装依赖
echo "安装项目依赖..."
$PYTHON_CMD -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo
    echo -e "${RED}错误: 依赖安装失败！${NC}"
    echo "常见解决方案:"
    echo "1. 检查网络连接"
    echo "2. 使用Python 3.12.x版本"
    echo "3. 手动安装: pip install opencv-python numpy librosa moviepy lxml scipy matplotlib pydub mediapipe"
    echo "4. Ubuntu/Debian需要: sudo apt install python3-dev build-essential"
    exit 1
fi

echo
echo -e "${GREEN}===================================="
echo "安装完成！"
echo "====================================${NC}"
echo
echo "使用方法:"
echo "  $PYTHON_CMD tennis_editor.py your_video.mp4"
echo
echo "进阶选项:"
echo "  $PYTHON_CMD tennis_editor.py your_video.mp4 -o output.mlt --min-duration 3.0"
echo
echo "配置文件: config.py"
echo "说明文档: README.md"
echo

# 创建便捷启动脚本
echo "创建便捷启动脚本..."
cat > tennis_editor << EOF
#!/bin/bash
$PYTHON_CMD "$(dirname "\$0")/tennis_editor.py" "\$@"
EOF
chmod +x tennis_editor

echo -e "${GREEN}已创建便捷启动脚本: ./tennis_editor${NC}"
echo "现在可以使用: ./tennis_editor your_video.mp4"