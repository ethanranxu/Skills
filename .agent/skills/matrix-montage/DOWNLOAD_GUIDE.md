# 黑客帝国视频片段下载指南

基于搜索结果，以下是推荐的高质量片段：

## 🎯 推荐片段列表

### 1. 子弹时间场景 (Bullet Time)
**YouTube 搜索**: "The Matrix bullet time scene 4k"
- The Matrix (1999) 4K HDR - First live action Bullet time
- The Matrix 3D - Bullet Time (4K 60fps)

### 2. 经典战斗场景
**YouTube 搜索**: "The Matrix best fight scenes"
推荐视频：
- **大厅枪战**: "Neo and Trinity Lobby Shootout"
- **地铁战斗**: "Neo vs Mr. Smith Subway Fight"  
- **屋顶战斗**: "Matrix Rooftop Battle"
- **Neo vs Morpheus**: 训练场景

### 3. 标志性片段
- **红蓝药丸场景**: "Matrix red pill blue pill scene"
- **勺子场景**: "Matrix there is no spoon"
- **Wake up Neo**: "Matrix wake up Neo scene"

## 📥 下载步骤

### 方法 1：手动搜索下载（推荐）

1. **在 YouTube 搜索**上述关键词
2. **找到喜欢的视频**，复制视频 URL
3. **使用 yt-dlp 下载**：

```bash
# 切换到项目目录
cd c:\Users\RX\Documents\开发测试\Skills\matrix-montage

# 下载视频（替换 VIDEO_URL）
python ..\yt-dlp\scripts\download_video.py "VIDEO_URL" --output-dir .\public\videos -t "%(title)s.%(ext)s"

# 示例：下载子弹时间场景
python ..\yt-dlp\scripts\download_video.py "https://www.youtube.com/watch?v=XXXXX" --output-dir .\public\videos -t "bullet_time.%(ext)s"
```

### 方法 2：批量下载脚本

创建 `download_matrix_clips.ps1` 脚本：

```powershell
# 设置变量
$ytdlp = "..\yt-dlp\scripts\download_video.py"
$outdir = ".\public\videos"

# 片段 URL（需要替换为实际 URL）
$clips = @{
    "bullet_time" = "https://www.youtube.com/watch?v=XXXXX"
    "lobby_fight" = "https://www.youtube.com/watch?v=XXXXX"
    "subway_fight" = "https://www.youtube.com/watch?v=XXXXX"
}

# 下载每个片段
foreach ($name in $clips.Keys) {
    Write-Host "下载: $name"
    python $ytdlp $clips[$name] --output-dir $outdir -t "$name.%(ext)s"
}
```

## 🎬 下载建议

### 质量设置
```bash
# 最佳质量 MP4
python ..\yt-dlp\scripts\download_video.py "URL" --output-dir .\public\videos --quality "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]"

# 720p（推荐，文件较小）
python ..\yt-dlp\scripts\download_video.py "URL" --output-dir .\public\videos --quality "bestvideo[height<=720]+bestaudio/best[height<=720]"
```

### 下载片段（节省时间）
如果视频很长，只下载特定时段：

```bash
# 使用 yt-dlp 的 --download-sections 参数
yt-dlp "URL" --download-sections "*0:00-0:30" -o ".\public\videos\clip.mp4"
```

## ⚠️ 重要提示

1. **版权**: 仅供个人学习使用，不要公开分发
2. **文件大小**: 建议单个片段 < 50MB，720p 即可
3. **时长**: 每个片段 3-10 秒最佳
4. **格式**: 确保下载为 MP4 格式

## 📝 下载检查清单

下载完成后确保：
- [ ] 文件在 `public/videos/` 目录
- [ ] 文件格式为 `.mp4`
- [ ] 可以用播放器正常播放
- [ ] 文件名简洁（如 `bullet_time.mp4`）

## 🔄 下一步

下载完成后，查看 `INTEGRATION_GUIDE.md` 了解如何将视频集成到 Remotion 项目中。
