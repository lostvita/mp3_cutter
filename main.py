import click
import os
import sys
import math

# 添加当前目录到 sys.path，防止模块导入失败
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.probe import get_duration
from core.cutter import run_ffmpeg_cut
from utils.formatting import parse_time_to_seconds, seconds_to_hms

@click.group()
def cli():
    """MP3 Cutter Tool: 裁剪 MP3 文件的命令行工具"""
    pass

@cli.command(name='range')
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--start', required=True, help='开始时间 (e.g. 00:01:30 or 90)')
@click.option('--end', required=True, help='结束时间 (e.g. 00:02:00 or 120)')
@click.option('--output-dir', default='output', help='输出目录')
def cut_range(input_file, start, end, output_dir):
    """指定开始和结束时间进行裁剪 (Range Mode)"""
    try:
        start_sec = parse_time_to_seconds(start)
        end_sec = parse_time_to_seconds(end)
    except ValueError as e:
        click.echo(f"Error parsing time: {e}", err=True)
        return

    if start_sec >= end_sec:
        click.echo("Error: Start time must be less than end time.", err=True)
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    base_name = os.path.splitext(os.path.basename(input_file))[0]
    out_name = f"{base_name}_{int(start_sec)}_{int(end_sec)}.mp3"
    output_path = os.path.join(output_dir, out_name)

    click.echo(f"Cutting from {start} ({start_sec}s) to {end} ({end_sec}s)...")
    run_ffmpeg_cut(input_file, output_path, start=start_sec, end=end_sec)
    click.echo(f"Done! Output saved to: {output_path}")


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--parts', type=int, help='等分的份数 (例如: 10)')
@click.option('--duration', type=str, help='每个片段的时长 (例如: 60s 或 00:01:00)')
@click.option('--output-dir', default='output', help='输出目录')
def split(input_file, parts, duration, output_dir):
    """分割音频：支持按份数(N份)或按时长(每N秒)分割"""
    
    # 互斥参数校验
    if parts is None and duration is None:
        click.echo("Error: You must specify either --parts or --duration.", err=True)
        return
    if parts is not None and duration is not None:
        click.echo("Error: Cannot specify both --parts and --duration.", err=True)
        return

    total_duration = get_duration(input_file)
    click.echo(f"Total duration: {seconds_to_hms(total_duration)} ({total_duration}s)")
    
    segment_length = 0
    num_parts = 0

    # 模式 1: 按固定时长切分
    if duration:
        try:
            segment_length = parse_time_to_seconds(duration)
        except ValueError as e:
            click.echo(f"Error parsing duration: {e}", err=True)
            return
            
        if segment_length <= 0:
            click.echo("Error: Duration must be positive.", err=True)
            return
            
        num_parts = math.ceil(total_duration / segment_length)
        click.echo(f"Splitting into approx {num_parts} parts, {segment_length}s each.")

    # 模式 2: 按份数切分
    else:
        if parts <= 0:
            click.echo("Error: Parts must be a positive integer.", err=True)
            return
        num_parts = parts
        segment_length = total_duration / parts
        click.echo(f"Splitting into {parts} parts, approx {segment_length:.2f}s each.")

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    base_name = os.path.splitext(os.path.basename(input_file))[0]

    for i in range(num_parts):
        start = i * segment_length
        
        # 最后一个片段处理
        if i == num_parts - 1:
            end = None # 到文件末尾
            end_label = "End"
        else:
            end = (i + 1) * segment_length
            # 修正：虽然 ffmpeg 容忍超出时长，但显示上最好不要超过总时长
            if end > total_duration:
                end = total_duration
            end_label = seconds_to_hms(end)

        start_label = seconds_to_hms(start)
        click.echo(f"Processing Part {i+1}/{num_parts}: {start_label} -> {end_label}")

        out_name = f"{base_name}_part{i+1}.mp3"
        output_path = os.path.join(output_dir, out_name)
        
        run_ffmpeg_cut(input_file, output_path, start=start, end=end)

    click.echo("All parts done.")

if __name__ == '__main__':
    cli()
