def parse_time_to_seconds(time_str):
    """
    将时间字符串转换为秒 (float)。
    支持格式:
    - "MM:SS"
    - "HH:MM:SS"
    - "SS" (纯数字)
    """
    if not time_str:
        return 0.0
    
    parts = time_str.split(':')
    parts = [float(p) for p in parts]
    
    if len(parts) == 1:
        return parts[0]
    elif len(parts) == 2:
        # MM:SS
        return parts[0] * 60 + parts[1]
    elif len(parts) == 3:
        # HH:MM:SS
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    else:
        raise ValueError(f"Invalid time format: {time_str}")

def seconds_to_hms(seconds):
    """
    将秒数转换为 HH:MM:SS 格式，方便日志显示
    """
    m, s = divmod(seconds, 60)
    h, m = divmod(m, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}"
