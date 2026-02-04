# yt-dlp 常用选项参考

本文档列出 yt-dlp 最常用的命令行选项，供高级用户参考。

## 格式选择 (-f, --format)

选择下载的视频/音频格式。

### 常用格式选择器

```bash
# 最佳质量（视频+音频）
-f "bestvideo+bestaudio/best"

# 最差质量（节省空间）
-f worst

# 特定分辨率
-f "bestvideo[height<=720]+bestaudio/best[height<=720]"

# 只下载音频（最佳质量）
-f bestaudio

# 按格式代码
-f 137+140  # 使用 get_video_info.py --show-formats 查看格式代码
```

### 格式过滤

```bash
# 只下载 MP4 格式
-f "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]"

# 限制文件大小（小于 100MB）
-f "best[filesize<100M]"

# 指定视频编码
-f "bestvideo[vcodec^=avc]+bestaudio/best"
```

## 输出模板 (-o, --output)

自定义输出文件名。

### 常用模板变量

- `%(title)s` - 视频标题
- `%(id)s` - 视频 ID
- `%(ext)s` - 文件扩展名
- `%(uploader)s` - 上传者
- `%(upload_date)s` - 上传日期 (YYYYMMDD)
- `%(duration)s` - 时长（秒）
- `%(resolution)s` - 分辨率（如 1920x1080）

### 示例

```bash
# 标题 + ID
-o "%(title)s-%(id)s.%(ext)s"

# 按上传者分类
-o "%(uploader)s/%(title)s.%(ext)s"

# 按日期分类
-o "%(upload_date)s/%(title)s.%(ext)s"

# 带分辨率信息
-o "%(title)s [%(resolution)s].%(ext)s"
```

## 字幕选项

### 下载字幕

```bash
# 下载自动生成的字幕
--write-auto-sub

# 下载人工字幕
--write-sub

# 指定字幕语言
--sub-lang zh-Hans,zh-Hant,en

# 字幕格式
--sub-format srt  # 或 vtt, ass 等

# 将字幕嵌入视频
--embed-subs
```

## 音频提取

```bash
# 提取音频
-x, --extract-audio

# 指定音频格式
--audio-format mp3  # 或 m4a, wav, flac, opus 等

# 指定音频质量
--audio-quality 192K  # 比特率
```

## 播放列表选项

```bash
# 不下载播放列表（只下载单个视频）
--no-playlist

# 下载整个播放列表
--yes-playlist

# 下载播放列表的特定范围
--playlist-start 5 --playlist-end 10

# 下载特定项目
--playlist-items 1,3,5-7
```

## 下载控制

```bash
# 限速（如 50K, 1M）
-r, --limit-rate 1M

# 重试次数
--retries 10

# 继续未完成的下载
--continue

# 不覆盖已存在文件
--no-overwrites
```

## 认证选项

```bash
# 用户名密码
-u USERNAME -p PASSWORD

# 使用 cookies 文件
--cookies cookies.txt

# 视频密码（某些平台）
--video-password PASSWORD
```

## 后处理选项

```bash
# 嵌入元数据
--embed-metadata

# 嵌入缩略图
--embed-thumbnail

# 转换为 MP4
--recode-video mp4

# 执行命令（下载后）
--exec "echo Downloaded: %(title)s"
```

## 其他实用选项

```bash
# 安静模式（减少输出）
-q, --quiet

# 显示进度
--progress

# 忽略错误继续
--ignore-errors

# 代理
--proxy socks5://127.0.0.1:1080

# 用户代理
--user-agent "Mozilla/5.0..."
```

## 组合示例

### 下载高质量视频带字幕

```bash
yt-dlp -f "bestvideo[height<=1080]+bestaudio" \
       --write-sub --sub-lang zh-Hans,en \
       --embed-subs \
       -o "%(title)s.%(ext)s" \
       URL
```

### 下载音频播放列表

```bash
yt-dlp -x --audio-format mp3 \
       --audio-quality 192K \
       -o "%(playlist_index)s - %(title)s.%(ext)s" \
       PLAYLIST_URL
```

### 批量下载并转换

```bash
yt-dlp -f "best[height<=720]" \
       --recode-video mp4 \
       --embed-metadata \
       --embed-thumbnail \
       -o "downloads/%(title)s.%(ext)s" \
       URL
```

---

更多选项请参考官方文档：
- [yt-dlp GitHub](https://github.com/yt-dlp/yt-dlp)
- [完整选项列表](https://github.com/yt-dlp/yt-dlp#usage-and-options)
