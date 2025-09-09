# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

### Installation
```bash
pip install -r requirements.txt
```

### Basic Usage
```bash
python tennis_editor.py your_video.mp4
```

### Advanced Usage
```bash
python tennis_editor.py your_video.mp4 -o output.mlt --min-duration 5.0
```

### Parameters
- `input`: Input video file path
- `-o, --output`: Output MLT file path (default: output.mlt)
- `--min-duration`: Minimum segment duration in seconds (default: 5.0)

## Code Architecture

### Core Components

**TennisVideoAnalyzer** (`tennis_editor.py:22-168`)
- Main analysis engine using MediaPipe Pose detection and librosa audio analysis
- `analyze_video()`: Orchestrates the full analysis pipeline
- `_detect_swing_events()`: Uses MediaPipe to track wrist movement for swing detection
- `_analyze_audio()`: Processes audio peaks to identify ball hit sounds
- `_merge_events()`: Combines pose and audio events into coherent segments

**ShotcutExporter** (`tennis_editor.py:170-207`)
- Generates Shotcut MLT project files from analyzed segments
- Creates XML structure compatible with Shotcut video editor

**ClipSegment** (`tennis_editor.py:15-20`)
- Data class representing video segments with start/end times, confidence, and type

### Key Processing Pipeline
1. **Pose Analysis**: MediaPipe tracks body keypoints, specifically right wrist movement from back-view angle
2. **Audio Analysis**: librosa detects audio peaks using RMS energy analysis
3. **Event Merging**: Combines visual and audio events with configurable gap thresholds
4. **Segment Generation**: Creates time-bounded clips with padding buffers
5. **MLT Export**: Outputs Shotcut-compatible project files

### Configuration
All detection parameters are centralized in `config.py`:
- MediaPipe confidence thresholds
- Swing movement sensitivity (`SWING_MOVEMENT_THRESHOLD`)
- Audio peak detection factors (`AUDIO_PEAK_THRESHOLD_FACTOR`)
- Segment timing parameters (`SEGMENT_GAP_THRESHOLD`, padding values)

### Output Files
- `.mlt`: Shotcut project file for direct import
- `_segments.json`: Segment metadata for further processing

### Technical Notes
- Optimized for back-view tennis footage
- Uses 30 FPS assumption for MLT frame calculations
- Processes video frame-by-frame with progress logging every 100 frames
- Audio converted to mono at 22050 Hz sample rate for analysis