---
name: yt-dlp
description: 使用 yt-dlp 下载在线视频。当用户提供视频链接并请求下载时触发，支持 YouTube、Bilibili、Twitter、Instagram 等主流视频平台。可以下载视频、提取音频、获取字幕、查看视频信息等。
---

# yt-dlp Skill

使用强大的 yt-dlp 工具下载在线视频。

## 快速开始

### 1. 检查 yt-dlp 安装

脚本会自动检查 yt-dlp 是否已安装。如果未安装，会显示安装指引。

**安装方法：**

```bash
# 使用 pip 安装
pip install yt-dlp

# 或使用其他包管理器
# Windows: winget install yt-dlp
# macOS: brew install yt-dlp
```

更多安装方式：https://github.com/yt-dlp/yt-dlp#installation

### 2. 基本用法

#### 下载视频

使用 `scripts/download_video.py` 下载视频：

```bash
# 基本下载（最佳质量）
python scripts/download_video.py "VIDEO_URL"

# 指定输出目录
python scripts/download_video.py "VIDEO_URL" --output-dir ./downloads

# 自定义文件名模板
python scripts/download_video.py "VIDEO_URL" -t "%(title)s-%(id)s.%(ext)s"

# 下载字幕
python scripts/download_video.py "VIDEO_URL" --download-subs

# 只提取音频
python scripts/download_video.py "VIDEO_URL" --extract-audio --audio-format mp3
```

#### 查看视频信息

在下载前使用 `scripts/get_video_info.py` 查看视频信息：

```bash
# 查看基本信息
python scripts/get_video_info.py "VIDEO_URL"

# 查看所有可用格式
python scripts/get_video_info.py "VIDEO_URL" --show-formats
```

## 工作流程

### 标准下载流程

1. **（可选）查看视频信息**
   - 运行 `get_video_info.py` 获取视频元数据
   - 查看可用格式、质量选项、时长等

2. **执行下载**
   - 运行 `download_video.py` 并指定参数
   - 脚本会自动检查 yt-dlp 安装状态
   - 显示下载进度和结果

3. **确认下载位置**
   - 脚本完成后会显示文件保存路径
   - 默认保存在当前目录

### 常见场景

#### 场景 1: 下载 YouTube 视频

```bash
python scripts/download_video.py "https://www.youtube.com/watch?v=xxxxx" --output-dir ./videos
```

#### 场景 2: 从 Bilibili 下载视频带字幕

```bash
python scripts/download_video.py "https://www.bilibili.com/video/BVxxxxx" --download-subs
```

#### 场景 3: 提取音乐播放列表的音频

```bash
# 注意：默认 --no-playlist，需要手动调用 yt-dlp 下载播放列表
yt-dlp -x --audio-format mp3 -o "%(playlist_index)s - %(title)s.%(ext)s" "PLAYLIST_URL"
```

#### 场景 4: 下载特定质量的视频

```bash
python scripts/download_video.py "VIDEO_URL" --quality "bestvideo[height<=720]+bestaudio"
```

## 高级选项

对于更复杂的需求，参考 `references/common_options.md` 了解 yt-dlp 的高级参数。

常用高级功能：
- **格式选择**：精确控制视频/音频质量
- **输出模板**：自定义文件名格式
- **字幕选项**：多语言字幕下载和嵌入
- **播放列表处理**：批量下载
- **后处理**：格式转换、元数据嵌入

查看参考文档：

```bash
# 阅读 references/common_options.md
```

## 支持的平台

yt-dlp 支持 1000+ 个网站，包括但不限于：

- YouTube
- Bilibili
- Twitter / X
- Instagram
- Facebook
- TikTok
- Reddit
- Twitch
- 等等...

完整列表：https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md

## 故障排除

### yt-dlp 未安装

**症状：** 脚本显示"yt-dlp 未安装"

**解决：**
```bash
pip install yt-dlp
```

### 下载失败

**常见原因：**
1. **网络问题** - 检查网络连接或使用代理
2. **URL 无效** - 确认视频链接正确且可访问
3. **版本过旧** - 更新 yt-dlp：`pip install -U yt-dlp`
4. **地理限制** - 使用 VPN 或代理

**调试方法：**
```bash
# 直接运行 yt-dlp 查看详细错误
yt-dlp --verbose "VIDEO_URL"
```

### 特定网站问题

某些网站可能需要特殊处理：

- **需要登录**: 使用 `--cookies` 选项
- **需要验证码**: 某些平台暂不支持自动化
- **限制速率**: 使用 `--limit-rate` 限速

## 注意事项

- 遵守视频平台的服务条款
- 尊重版权，仅下载有权使用的内容
- 某些平台可能限制或禁止自动化下载
- 定期更新 yt-dlp 以保持兼容性

## 相关资源

- **yt-dlp 官方仓库**: https://github.com/yt-dlp/yt-dlp
- **使用文档**: https://github.com/yt-dlp/yt-dlp#usage-and-options
- **支持的网站**: https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md
