# MP3 Cutter Tool

一个简单、高效的 MP3 音频裁剪与分割命令行工具 (CLI)。
基于 Python 和 FFmpeg 构建，支持无损裁剪（Stream Copy），速度极快且不降低音质。

## 功能特性

*   **Range Mode (指定范围裁剪)**：根据开始和结束时间精确裁剪片段。
*   **Split Mode (自动分割)**：
    *   **按份数**：将音频等分为 N 份。
    *   **按时长**：每隔 N 秒（或指定时长）自动切分一段。
*   **无损处理**：直接复制音频流，无需重新编码。
*   **智能解析**：支持多种时间格式（如 `00:01:30`, `90`, `1:30`）。

## 环境依赖

*   Python 3.6+
*   [FFmpeg](https://ffmpeg.org/) (必须安装并在系统 PATH 中)

### 安装 Python 依赖

```bash
pip install -r requirements.txt
```

## 使用指南

### 1. 查看帮助

```bash
python main.py --help
```

### 2. Range 模式 (精确裁剪)

裁剪从 `00:01:30` 到 `00:02:00` 的片段：

```bash
python main.py range input.mp3 --start 00:01:30 --end 00:02:00
```

或者使用秒数：

```bash
python main.py range input.mp3 --start 90 --end 120
```

*   **输出**：默认保存在 `output/` 目录下，文件名如 `input_90_120.mp3`。

### 3. Split 模式 (自动分割)

**方式 A：按份数等分**
将音频切分为 5 等份：

```bash
python main.py split input.mp3 --parts 5
```

**方式 B：按固定时长切分**
每 60 秒切分为一段：

```bash
python main.py split input.mp3 --duration 60
```
或者使用时间格式（每 5 分钟）：
```bash
python main.py split input.mp3 --duration 00:05:00
```

## 常见问题

**Q: 报错 `'ffprobe' not found` 或 `'ffmpeg' not found`？**
A: 请确保你的电脑上安装了 FFmpeg。
- **macOS**: `brew install ffmpeg`
- **Windows**: 下载并解压 FFmpeg，将 `bin` 目录添加到系统环境变量 Path 中。
- **Linux**: `sudo apt install ffmpeg`

## 目录结构

```
.
├── core/
│   ├── cutter.py       # FFmpeg 调用封装
│   └── probe.py        # FFprobe 元数据探测
├── utils/
│   └── formatting.py   # 时间格式转换工具
├── main.py             # CLI 入口文件
├── requirements.txt    # Python 依赖
└── output/             # 默认输出目录
```

