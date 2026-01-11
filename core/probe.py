import subprocess
import json
import shutil
import sys

def get_duration(file_path):
    """
    使用 ffprobe 获取音频文件的总时长 (float, 秒)
    """
    if not shutil.which("ffprobe"):
        print("Error: 'ffprobe' not found. Please install FFmpeg.", file=sys.stderr)
        sys.exit(1)

    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        file_path
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        return float(data['format']['duration'])
    except subprocess.CalledProcessError as e:
        print(f"Error reading file info: {e}", file=sys.stderr)
        sys.exit(1)
    except (KeyError, ValueError, json.JSONDecodeError):
        print("Error: Could not parse duration from ffprobe output.", file=sys.stderr)
        sys.exit(1)
