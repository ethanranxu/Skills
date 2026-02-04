# 黑客帝国视频快速下载工具
# 使用方法：运行脚本后，粘贴 YouTube URL 即可自动下载

$ErrorActionPreference = "Stop"

$ytdlpScript = "..\yt-dlp\scripts\download_video.py"
$outputDir = ".\public\videos"

# 创建输出目录
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "  🎬 黑客帝国视频快速下载工具" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""
Write-Host "📋 推荐搜索（在 YouTube 搜索后复制链接）:" -ForegroundColor Yellow
Write-Host "  1. The Matrix bullet time scene 4k" -ForegroundColor Gray
Write-Host "  2. Matrix lobby shootout scene" -ForegroundColor Gray
Write-Host "  3. Matrix Neo vs Agent Smith subway fight" -ForegroundColor Gray
Write-Host "  4. Matrix rooftop chase scene" -ForegroundColor Gray
Write-Host "  5. Matrix best action scenes compilation" -ForegroundColor Gray
Write-Host ""
Write-Host "提示: 按 Ctrl+C 退出" -ForegroundColor DarkGray
Write-Host ""

$count = 1
$downloadedFiles = @()

while ($count -le 5) {
    Write-Host "[$count/5] " -NoNewline -ForegroundColor Cyan
    Write-Host "请粘贴 YouTube 视频链接: " -NoNewline -ForegroundColor White
    
    $url = Read-Host
    
    if ([string]::IsNullOrWhiteSpace($url)) {
        Write-Host "  ⚠️  URL 为空，跳过" -ForegroundColor Yellow
        continue
    }
    
    # 验证 URL
    if ($url -notmatch "youtube\.com|youtu\.be") {
        Write-Host "  ❌ 无效的 YouTube 链接，请重试" -ForegroundColor Red
        continue
    }
    
    # 生成文件名
    $fileName = "clip_$count"
    
    Write-Host "  📥 正在下载..." -ForegroundColor Cyan
    
    try {
        # 下载视频 (720p, MP4 格式)
        $output = python $ytdlpScript $url `
            --output-dir $outputDir `
            -t "$fileName.%(ext)s" `
            --quality "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]" `
            2>&1
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  ✅ 下载成功: $fileName.mp4" -ForegroundColor Green
            $downloadedFiles += $fileName
            $count++
        }
        else {
            Write-Host "  ❌ 下载失败，请重试" -ForegroundColor Red
            Write-Host "  错误: $output" -ForegroundColor DarkRed
        }
    }
    catch {
        Write-Host "  ❌ 下载出错: $_" -ForegroundColor Red
    }
    
    Write-Host ""
}

# 总结
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host "  ✨ 下载完成！" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Cyan
Write-Host ""
Write-Host "已下载 $($downloadedFiles.Count) 个视频:" -ForegroundColor Yellow

# 显示文件详情
$files = Get-ChildItem -Path $outputDir -Filter "*.mp4" -ErrorAction SilentlyContinue
foreach ($file in $files) {
    $sizeMB = [math]::Round($file.Length / 1MB, 2)
    Write-Host "  ✓ $($file.Name) - $sizeMB MB" -ForegroundColor Gray
}

Write-Host ""
Write-Host "📁 保存位置: $outputDir" -ForegroundColor Cyan
Write-Host "📖 下一步: 查看 INTEGRATION_GUIDE.md 了解如何集成" -ForegroundColor Cyan
Write-Host ""
