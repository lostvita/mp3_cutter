import subprocess
import shutil
import sys
import os

def run_ffmpeg_cut(input_file, output_file, start=None, end=None):
    """
    调用 ffmpeg 执行裁剪。
    start, end: 秒数 (float)
    """
    if not shutil.which("ffmpeg"):
        print("Error: 'ffmpeg' not found. Please install FFmpeg.", file=sys.stderr)
        sys.exit(1)

    # 构造命令: ffmpeg -y -i input ...
    cmd = ["ffmpeg", "-y", "-i", input_file]
    
    # 采用先 -ss 后 -to 的方式放在 -i 之后，这样 -to 代表结束时间点
    if start is not None:
        cmd.extend(["-ss", str(start)])
    
    if end is not None:
        cmd.extend(["-to", str(end)])
        
    cmd.extend(["-c", "copy", output_file])
    
    try:
        # 运行并捕获错误，隐藏标准输出
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as e:
        print(f"Error during cutting: {e.stderr.decode()}", file=sys.stderr)
        sys.exit(1)
