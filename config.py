"""設定檔 - 可調整參數以優化偵測效果"""

# MediaPipe 設定
POSE_DETECTION_CONFIDENCE = 0.5
POSE_TRACKING_CONFIDENCE = 0.5

# 揮拍偵測參數
SWING_MOVEMENT_THRESHOLD = 0.1  # 手腕移動閾值
SHOULDER_ROTATION_THRESHOLD = 15  # 肩膀旋轉角度閾值（度）

# 音訊分析參數
AUDIO_SAMPLE_RATE = 22050
AUDIO_PEAK_THRESHOLD_FACTOR = 2.0  # 峰值閾值 = mean + factor * std
AUDIO_HOP_LENGTH = 512
AUDIO_FRAME_LENGTH = 2048

# 片段生成參數
SEGMENT_GAP_THRESHOLD = 3.0  # 事件間隔超過此秒數則分割片段
SEGMENT_PADDING_BEFORE = 1.0  # 片段開始前的緩衝時間
SEGMENT_PADDING_AFTER = 1.0   # 片段結束後的緩衝時間
MIN_SEGMENT_DURATION = 5.0    # 最短片段長度

# 進階偵測參數
USE_BALL_DETECTION = False  # 是否啟用球偵測（較耗資源）
BALL_COLOR_RANGE = {
    'lower': (30, 150, 100),  # HSV 下界
    'upper': (50, 255, 255)   # HSV 上界
}

# 輸出設定
OUTPUT_FPS = 30
OUTPUT_RESOLUTION = (1920, 1080)