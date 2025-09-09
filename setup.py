#!/usr/bin/env python3
"""
网球影片自动剪辑工具 - 安装检查脚本
用于验证环境配置和依赖安装
"""

import sys
import subprocess
import importlib
import platform

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    print(f"Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major != 3:
        print("❌ 错误: 需要Python 3.x")
        return False
        
    if version.minor < 8:
        print("❌ 警告: Python版本过低，建议使用3.12.x")
        return False
    elif version.minor == 13:
        print("⚠️  警告: Python 3.13可能与MediaPipe不兼容")
        return True
    elif version.minor == 12:
        print("✅ 推荐版本: Python 3.12.x")
        return True
    else:
        print("✅ Python版本可用")
        return True

def check_module(module_name, display_name=None):
    """检查模块是否可导入"""
    if display_name is None:
        display_name = module_name
        
    try:
        module = importlib.import_module(module_name)
        version = getattr(module, '__version__', '未知版本')
        print(f"✅ {display_name}: {version}")
        return True
    except ImportError as e:
        print(f"❌ {display_name}: 未安装 ({e})")
        return False

def check_dependencies():
    """检查所有依赖"""
    print("\n=== 检查依赖包 ===")
    
    dependencies = [
        ('cv2', 'OpenCV'),
        ('mediapipe', 'MediaPipe'),
        ('numpy', 'NumPy'),
        ('librosa', 'Librosa'),
        ('scipy', 'SciPy'),
        ('matplotlib', 'Matplotlib'),
        ('lxml', 'LXML'),
        ('pydub', 'PyDub'),
    ]
    
    all_ok = True
    for module_name, display_name in dependencies:
        if not check_module(module_name, display_name):
            all_ok = False
    
    # 特殊检查MoviePy
    try:
        from moviepy.video.io.VideoFileClip import VideoFileClip
        print("✅ MoviePy: 可用")
    except ImportError as e:
        print(f"❌ MoviePy: 导入失败 ({e})")
        all_ok = False
    
    return all_ok

def check_system_info():
    """显示系统信息"""
    print("=== 系统信息 ===")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print(f"处理器: {platform.processor()}")
    print(f"Python路径: {sys.executable}")

def test_core_functionality():
    """测试核心功能"""
    print("\n=== 测试核心功能 ===")
    
    try:
        # 测试MediaPipe初始化
        import mediapipe as mp
        mp_pose = mp.solutions.pose
        pose = mp_pose.Pose(min_detection_confidence=0.5)
        pose.close()
        print("✅ MediaPipe姿态检测: 初始化成功")
    except Exception as e:
        print(f"❌ MediaPipe姿态检测: 失败 ({e})")
        return False
    
    try:
        # 测试OpenCV
        import cv2
        print(f"✅ OpenCV: 版本 {cv2.__version__}")
    except Exception as e:
        print(f"❌ OpenCV: 失败 ({e})")
        return False
    
    try:
        # 测试音频处理
        import librosa
        import numpy as np
        # 创建测试音频信号
        sr = 22050
        duration = 1
        t = np.linspace(0, duration, sr * duration)
        y = np.sin(2 * np.pi * 440 * t)  # 440Hz正弦波
        energy = librosa.feature.rms(y=y)[0]
        print("✅ 音频分析: 功能正常")
    except Exception as e:
        print(f"❌ 音频分析: 失败 ({e})")
        return False
    
    return True

def main():
    """主函数"""
    print("网球影片自动剪辑工具 - 环境检查")
    print("=" * 50)
    
    # 系统信息
    check_system_info()
    print()
    
    # Python版本检查
    python_ok = check_python_version()
    
    # 依赖检查
    deps_ok = check_dependencies()
    
    # 功能测试
    func_ok = test_core_functionality()
    
    # 总结
    print("\n=== 检查结果 ===")
    if python_ok and deps_ok and func_ok:
        print("🎉 环境配置完整，可以正常使用！")
        print("\n使用方法:")
        print("  python tennis_editor.py your_video.mp4")
        return 0
    else:
        print("⚠️  环境配置不完整，请安装缺失的依赖:")
        print("  pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    sys.exit(main())