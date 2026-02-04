"""
黑客帝国视频片段下载脚本
使用 yt-dlp 下载 YouTube 上的黑客帝国片段
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'yt-dlp', 'scripts'))

from download_video import main as download_video

# 推荐的黑客帝国片段（示例URL，需要替换为实际链接）
MATRIX_CLIPS = [
    {
        'name': 'bullet_time',
        'url': 'https://www.youtube.com/watch?v=EXAMPLE1',  # 需要实际URL
        'description': '子弹时间场景'
    },
    {
        'name': 'red_pill',
        'url': 'https://www.youtube.com/watch?v=EXAMPLE2',  # 需要实际URL
        'description': '红蓝药丸场景'
    },
    {
        'name': 'fight_scene',
        'url': 'https://www.youtube.com/watch?v=EXAMPLE3',  # 需要实际URL
        'description': 'Neo vs Smith 战斗'
    },
]

def download_matrix_clips(output_dir='../public/videos'):
    """下载所有黑客帝国片段到指定目录"""
    
    os.makedirs(output_dir, exist_ok=True)
    
    print("🎬 开始下载黑客帝国视频片段...\n")
    
    for clip in MATRIX_CLIPS:
        print(f"📥 下载: {clip['description']}")
        print(f"   URL: {clip['url']}")
        
        # 使用 yt-dlp 下载
        # 参数: URL, 输出目录, 文件名模板
        try:
            # 这里调用 yt-dlp skill 的下载脚本
            # 你需要替换为实际的视频URL
            print(f"   ⚠️  请手动替换实际的视频URL")
            print(f"   命令: python ../../yt-dlp/scripts/download_video.py \"{clip['url']}\" --output-dir {output_dir} -t \"{clip['name']}.%(ext)s\"\n")
        except Exception as e:
            print(f"   ❌ 下载失败: {e}\n")
            continue
    
    print("✅ 下载完成！")

if __name__ == '__main__':
    download_matrix_clips()
