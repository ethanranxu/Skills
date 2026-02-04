#!/usr/bin/env python3
"""
yt-dlp 视频下载脚本

使用 yt-dlp 下载在线视频，支持 YouTube、Bilibili 等主流平台。
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path


def check_yt_dlp():
    """检查 yt-dlp 是否已安装"""
    # 先尝试直接调用 yt-dlp 命令
    try:
        result = subprocess.run(
            ["yt-dlp", "--version"],
            capture_output=True,
            text=True,
            check=False
        )
        if result.returncode == 0:
            return True, result.stdout.strip(), "yt-dlp"
    except FileNotFoundError:
        pass
    
    # 如果直接调用失败，尝试 Python 模块方式
    try:
        result = subprocess.run(
            ["python", "-m", "yt_dlp", "--version"],
            capture_output=True,
            text=True,
            check=False
        )
        if result.returncode == 0:
            return True, result.stdout.strip(), "python -m yt_dlp"
    except FileNotFoundError:
        pass
    
    return False, None, None


def download_video(url, output_dir=None, output_template=None, quality="best", 
                   download_subs=True, extract_audio=False, audio_format="mp3"):
    """
    下载视频
    
    Args:
        url: 视频 URL
        output_dir: 输出目录（默认：Windows 下载文件夹）
        output_template: 输出文件名模板
        quality: 视频质量（best/worst/格式代码）
        download_subs: 是否下载字幕（默认：True）
        extract_audio: 是否只提取音频
        audio_format: 音频格式（mp3/m4a/wav等）
    
    Returns:
        bool: 是否成功
    """
    # 检查 yt-dlp 安装
    installed, version, ytdlp_cmd = check_yt_dlp()
    if not installed:
        print("❌ 错误: yt-dlp 未安装")
        print("\n安装方法:")
        print("  pip install yt-dlp")
        print("或访问: https://github.com/yt-dlp/yt-dlp#installation")
        return False
    
    print(f"✅ 使用 yt-dlp 版本: {version}")
    print(f"   命令: {ytdlp_cmd}")
    
    # 创建输出目录（默认为 Windows 下载文件夹）
    if output_dir is None:
        output_dir = str(Path.home() / "Downloads")
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # 构建命令
    cmd = ytdlp_cmd.split()
    
    # 输出模板
    if output_template:
        cmd.extend(["-o", str(output_path / output_template)])
    else:
        cmd.extend(["-o", str(output_path / "%(title)s.%(ext)s")])
    
    # 质量选择
    if extract_audio:
        cmd.extend(["-x", "--audio-format", audio_format])
    else:
        if quality == "best":
            # 优先下载 mp4 格式
            cmd.extend(["-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/bestvideo+bestaudio/best"])
        elif quality == "worst":
            cmd.extend(["-f", "worst"])
        else:
            cmd.extend(["-f", quality])
    
    # 字幕（默认下载中文简体字幕）
    if download_subs:
        cmd.extend(["--write-sub", "--write-auto-sub", "--sub-lang", "zh-Hans"])
    
    # 其他选项
    cmd.extend([
        "--no-playlist",  # 不下载播放列表
        "--progress",      # 显示进度
    ])
    
    # 尝试使用 imageio-ffmpeg 提供的 ffmpeg
    try:
        import imageio_ffmpeg
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        cmd.extend(["--ffmpeg-location", ffmpeg_path])
        print(f"📹 使用 ffmpeg: {ffmpeg_path}")
    except ImportError:
        print("⚠️  未安装 imageio-ffmpeg，视频和音频可能无法合并")
        print("   提示: pip install imageio-ffmpeg")
    except Exception as e:
        print(f"⚠️  获取 ffmpeg 路径失败: {e}")
    
    # 添加 URL
    cmd.append(url)
    
    print(f"\n🚀 开始下载...")
    print(f"📍 输出目录: {output_path.absolute()}")
    print(f"🔗 视频链接: {url}\n")
    
    # 执行下载
    try:
        result = subprocess.run(cmd, check=False)
        if result.returncode == 0:
            print(f"\n✅ 下载完成!")
            print(f"📂 文件位置: {output_path.absolute()}")
            return True
        else:
            print(f"\n❌ 下载失败 (退出码: {result.returncode})")
            return False
    except Exception as e:
        print(f"\n❌ 下载出错: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="使用 yt-dlp 下载在线视频",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 下载视频到当前目录
  python download_video.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
  
  # 指定输出目录
  python download_video.py "URL" --output-dir ./downloads
  
  # 只提取音频
  python download_video.py "URL" --extract-audio --audio-format mp3
  
  # 下载字幕
  python download_video.py "URL" --download-subs
        """
    )
    
    parser.add_argument("url", help="视频 URL")
    parser.add_argument("-o", "--output-dir", default=None, 
                       help="输出目录 (默认: Windows 下载文件夹)")
    parser.add_argument("-t", "--output-template", 
                       help="输出文件名模板 (例: '%%(title)s-%%(id)s.%%(ext)s')")
    parser.add_argument("-q", "--quality", default="best",
                       help="视频质量 (默认: best)")
    parser.add_argument("-s", "--download-subs", action="store_true", default=True,
                       help="下载字幕 (默认: 开启)")
    parser.add_argument("--no-subs", action="store_false", dest="download_subs",
                       help="不下载字幕")
    parser.add_argument("-x", "--extract-audio", action="store_true",
                       help="只提取音频")
    parser.add_argument("-f", "--audio-format", default="mp3",
                       help="音频格式 (默认: mp3)")
    
    args = parser.parse_args()
    
    success = download_video(
        url=args.url,
        output_dir=args.output_dir,
        output_template=args.output_template,
        quality=args.quality,
        download_subs=args.download_subs,
        extract_audio=args.extract_audio,
        audio_format=args.audio_format
    )
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
