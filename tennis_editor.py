import cv2
import mediapipe as mp
import numpy as np
import librosa
from moviepy.video.io.VideoFileClip import VideoFileClip
from pathlib import Path
import json
from dataclasses import dataclass
from typing import List, Tuple, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ClipSegment:
    start_time: float
    end_time: float
    confidence: float
    type: str  # 'rally', 'serve', 'rest'
    
class TennisVideoAnalyzer:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        
    def analyze_video(self, video_path: str) -> List[ClipSegment]:
        """分析影片並找出打球片段"""
        logger.info(f"開始分析影片: {video_path}")
        
        # 載入影片
        cap = cv2.VideoCapture(video_path)
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # 階段1: 分析姿態
        logger.info("=== 階段 1/3: 開始姿態分析 ===")
        pose_events = self._detect_swing_events(cap, fps)
        logger.info(f"姿態分析完成，找到 {len(pose_events)} 個揮拍事件")
        
        # 階段2: 分析音訊
        logger.info("=== 階段 2/3: 開始音訊分析 ===")
        audio_events = self._analyze_audio(video_path)
        logger.info(f"音訊分析完成，找到 {len(audio_events)} 個音訊峰值")
        
        # 階段3: 合併分析結果
        logger.info("=== 階段 3/3: 合併事件並生成片段 ===")
        segments = self._merge_events(pose_events, audio_events)
        logger.info(f"事件合併完成，生成 {len(segments)} 個候選片段")
        
        cap.release()
        return segments
    
    def _detect_swing_events(self, cap, fps) -> List[Tuple[float, float]]:
        """偵測揮拍動作"""
        events = []
        frame_count = 0
        prev_wrist_pos = None
        swing_threshold = 0.1  # 手腕移動閾值
        
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break
                
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.pose.process(frame_rgb)
            
            if results.pose_landmarks:
                # 取得右手腕位置 (背部視角)
                right_wrist = results.pose_landmarks.landmark[self.mp_pose.PoseLandmark.RIGHT_WRIST]
                
                if prev_wrist_pos is not None:
                    # 計算手腕移動速度
                    movement = np.sqrt(
                        (right_wrist.x - prev_wrist_pos[0])**2 + 
                        (right_wrist.y - prev_wrist_pos[1])**2
                    )
                    
                    if movement > swing_threshold:
                        timestamp = frame_count / fps
                        events.append((timestamp, movement))
                
                prev_wrist_pos = (right_wrist.x, right_wrist.y)
            
            frame_count += 1
            
            if frame_count % 100 == 0:
                total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                progress_percent = (frame_count / total_frames) * 100
                logger.info(f"姿態分析進度: {frame_count}/{total_frames} frames ({progress_percent:.1f}%)")
        
        return events
    
    def _analyze_audio(self, video_path: str) -> List[Tuple[float, float]]:
        """分析音訊找出擊球聲"""
        logger.info("開始音訊分析...")
        
        # 載入音訊
        logger.info("載入影片音訊軌...")
        video = VideoFileClip(video_path)
        audio = video.audio
        
        # 轉換為 numpy array
        logger.info("轉換音訊格式...")
        sample_rate = 22050
        audio_array = audio.to_soundarray(fps=sample_rate)
        
        if len(audio_array.shape) > 1:
            audio_array = np.mean(audio_array, axis=1)
        
        # 偵測峰值（擊球聲）
        logger.info("分析音訊峰值以偵測擊球聲...")
        peaks = self._detect_audio_peaks(audio_array, sample_rate)
        
        video.close()
        return peaks
    
    def _detect_audio_peaks(self, audio: np.ndarray, sr: int) -> List[Tuple[float, float]]:
        """偵測音訊峰值"""
        # 計算短時能量
        hop_length = 512
        frame_length = 2048
        
        energy = librosa.feature.rms(y=audio, frame_length=frame_length, hop_length=hop_length)[0]
        
        # 找出峰值
        threshold = np.mean(energy) + 2 * np.std(energy)
        peaks = []
        
        for i, e in enumerate(energy):
            if e > threshold:
                time = i * hop_length / sr
                peaks.append((time, float(e)))
        
        return peaks
    
    def _merge_events(self, pose_events: List, audio_events: List) -> List[ClipSegment]:
        """合併姿態和音訊事件來判斷有效片段"""
        segments = []
        
        # 將相近的事件群組化
        all_events = [(t, 'pose') for t, _ in pose_events] + [(t, 'audio') for t, _ in audio_events]
        all_events.sort(key=lambda x: x[0])
        
        # 建立片段
        current_segment_start = None
        last_event_time = 0
        segment_gap_threshold = 3.0  # 3秒內沒有事件就結束片段
        
        for event_time, event_type in all_events:
            if current_segment_start is None:
                current_segment_start = max(0, event_time - 1.0)  # 提前1秒開始
            elif event_time - last_event_time > segment_gap_threshold:
                # 結束當前片段
                segments.append(ClipSegment(
                    start_time=current_segment_start,
                    end_time=last_event_time + 1.0,  # 延後1秒結束
                    confidence=0.8,
                    type='rally'
                ))
                current_segment_start = max(0, event_time - 1.0)
            
            last_event_time = event_time
        
        # 處理最後一個片段
        if current_segment_start is not None:
            segments.append(ClipSegment(
                start_time=current_segment_start,
                end_time=last_event_time + 1.0,
                confidence=0.8,
                type='rally'
            ))
        
        return segments

class ShotcutExporter:
    """輸出 Shotcut MLT 格式"""
    
    def export_mlt(self, video_path: str, segments: List[ClipSegment], output_path: str):
        """生成 Shotcut MLT 專案檔"""
        from lxml import etree
        
        # 建立 MLT 根元素
        mlt = etree.Element("mlt", version="7.16.0")
        
        # 建立 profile
        profile = etree.SubElement(mlt, "profile", 
                                  width="1920", height="1080", 
                                  frame_rate_num="30", frame_rate_den="1")
        
        # 建立 producer (原始影片)
        producer = etree.SubElement(mlt, "producer", id="producer0")
        property_resource = etree.SubElement(producer, "property", name="resource")
        property_resource.text = video_path
        
        # 建立 playlist
        playlist = etree.SubElement(mlt, "playlist", id="playlist0")
        
        # 加入片段
        for i, segment in enumerate(segments):
            entry = etree.SubElement(playlist, "entry", 
                                    producer="producer0",
                                    **{"in": str(int(segment.start_time * 30)),  # 假設 30 fps
                                       "out": str(int(segment.end_time * 30))})
        
        # 建立 tractor
        tractor = etree.SubElement(mlt, "tractor", id="tractor0")
        track = etree.SubElement(tractor, "track", producer="playlist0")
        
        # 寫入檔案
        tree = etree.ElementTree(mlt)
        tree.write(output_path, pretty_print=True, xml_declaration=True, encoding="UTF-8")
        logger.info(f"MLT 專案已儲存至: {output_path}")

def main():
    """主程式"""
    import argparse
    from pathlib import Path
    
    parser = argparse.ArgumentParser(description='網球影片自動剪輯工具')
    parser.add_argument('input', help='輸入影片路徑')
    parser.add_argument('-o', '--output', help='輸出 MLT 檔案路徑（預設與輸入檔案同名）')
    parser.add_argument('--min-duration', type=float, default=5.0, help='最短片段長度（秒）')
    
    args = parser.parse_args()
    
    # 如果沒有指定輸出檔名，使用與輸入檔案相同的名稱
    if not args.output:
        input_path = Path(args.input)
        args.output = str(input_path.with_suffix('.mlt'))
    
    # 開始完整分析流程
    logger.info("=== 開始網球影片自動剪輯 ===")
    analyzer = TennisVideoAnalyzer()
    segments = analyzer.analyze_video(args.input)
    
    # 過濾太短的片段
    logger.info(f"過濾長度小於 {args.min_duration} 秒的片段...")
    original_count = len(segments)
    segments = [s for s in segments if s.end_time - s.start_time >= args.min_duration]
    logger.info(f"過濾完成：{original_count} → {len(segments)} 個有效片段")
    
    if len(segments) > 0:
        logger.info("=== 有效片段列表 ===")
        total_duration = sum(seg.end_time - seg.start_time for seg in segments)
        for i, seg in enumerate(segments):
            duration = seg.end_time - seg.start_time
            logger.info(f"片段 {i+1}: {seg.start_time:.1f}s - {seg.end_time:.1f}s (長度: {duration:.1f}s)")
        logger.info(f"總計剪輯時間: {total_duration:.1f} 秒")
        
        # 輸出 Shotcut MLT
        logger.info("=== 生成 Shotcut 專案檔 ===")
        exporter = ShotcutExporter()
        exporter.export_mlt(args.input, segments, args.output)
    else:
        logger.warning("沒有找到符合條件的有效片段！")
    
    # 儲存片段資訊為 JSON
    json_output = args.output.replace('.mlt', '_segments.json')
    with open(json_output, 'w', encoding='utf-8') as f:
        json.dump([{
            'start': s.start_time,
            'end': s.end_time,
            'confidence': s.confidence,
            'type': s.type
        } for s in segments], f, indent=2)
    
    logger.info(f"片段資訊已儲存至: {json_output}")

if __name__ == "__main__":
    main()