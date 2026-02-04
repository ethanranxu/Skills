#!/usr/bin/env python3
"""
获取视频信息脚本

在下载前查看视频的元数据信息。
"""

import argparse
import subprocess
import sys
import json


def check_yt_dlp():
    """检查 yt-dlp 是否已安装"""
    try:
        result = subprocess.run(
            ["yt-dlp", "--version"],
            capture_output=True,
            text=True,
            check=False
        )
        return result.returncode == 0
    except FileNotFoundError:
        return False


def format_duration(seconds):
    """格式化时长"""
    if not seconds:
        return "未知"
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def format_filesize(bytes_size):
    """格式化文件大小"""
    if not bytes_size:
        return "未知"
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"


def get_video_info(url, show_formats=False):
    """
    获取视频信息
    
    Args:
        url: 视频 URL
        show_formats: 是否显示所有可用格式
    
    Returns:
        bool: 是否成功
    """
    # 检查 yt-dlp
    if not check_yt_dlp():
        print("❌ 错误: yt-dlp 未安装")
        print("\n安装方法:")
        print("  pip install yt-dlp")
        return False
    
    # 获取 JSON 格式的视频信息
    cmd = ["yt-dlp", "-J", "--no-playlist", url]
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False
        )
        
        if result.returncode != 0:
            print(f"❌ 获取信息失败: {result.stderr}")
            return False
        
        info = json.loads(result.stdout)
        
        # 显示基本信息
        print("\n" + "="*60)
        print("📹 视频信息")
        print("="*60)
        
        print(f"\n标题: {info.get('title', '未知')}")
        print(f"上传者: {info.get('uploader', '未知')}")
        print(f"时长: {format_duration(info.get('duration'))}")
        print(f"上传日期: {info.get('upload_date', '未知')}")
        print(f"观看次数: {info.get('view_count', 0):,}")
        print(f"点赞数: {info.get('like_count', 0):,}")
        
        if info.get('description'):
            desc = info['description'][:200]
            print(f"\n描述: {desc}{'...' if len(info['description']) > 200 else ''}")
        
        # 显示格式信息
        if show_formats and 'formats' in info:
            print("\n" + "="*60)
            print("📊 可用格式")
            print("="*60)
            
            formats = info['formats']
            print(f"\n共 {len(formats)} 个格式可用:\n")
            
            # 只显示有视频或音频的格式
            video_formats = [f for f in formats if f.get('vcodec') != 'none']
            audio_formats = [f for f in formats if f.get('acodec') != 'none' and f.get('vcodec') == 'none']
            
            if video_formats:
                print("视频格式:")
                for f in video_formats[:10]:  # 只显示前10个
                    format_id = f.get('format_id', '?')
                    ext = f.get('ext', '?')
                    resolution = f.get('resolution', '?')
                    filesize = format_filesize(f.get('filesize', 0))
                    vcodec = f.get('vcodec', '?')[:20]
                    acodec = f.get('acodec', '?')[:20]
                    print(f"  [{format_id:>5}] {ext:4} {resolution:10} {filesize:>12} (视频:{vcodec} 音频:{acodec})")
                
                if len(video_formats) > 10:
                    print(f"  ... 还有 {len(video_formats) - 10} 个格式")
            
            if audio_formats:
                print("\n音频格式:")
                for f in audio_formats[:5]:  # 只显示前5个
                    format_id = f.get('format_id', '?')
                    ext = f.get('ext', '?')
                    abr = f.get('abr', 0)
                    filesize = format_filesize(f.get('filesize', 0))
                    acodec = f.get('acodec', '?')[:20]
                    print(f"  [{format_id:>5}] {ext:4} {abr:>4}kbps {filesize:>12} ({acodec})")
        
        # 字幕信息
        if 'subtitles' in info and info['subtitles']:
            print(f"\n字幕语言: {', '.join(info['subtitles'].keys())}")
        
        print("\n" + "="*60)
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"❌ 解析信息失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 出错: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="获取视频信息",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 获取基本信息
  python get_video_info.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  
  # 显示所有可用格式
  python get_video_info.py "URL" --show-formats
        """
    )
    
    parser.add_argument("url", help="视频 URL")
    parser.add_argument("-f", "--show-formats", action="store_true",
                       help="显示所有可用格式")
    
    args = parser.parse_args()
    
    success = get_video_info(args.url, args.show_formats)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
