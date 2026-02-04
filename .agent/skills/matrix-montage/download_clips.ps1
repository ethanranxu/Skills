# 一键下载脚本（示例）
# 使用方法：将 YouTube URL 替换为实际链接后运行

$ErrorActionPreference = "Stop"

# 配置
$ytdlpScript = "..\yt-dlp\scripts\download_video.py"
$outputDir = ".\public\videos"

# 创建输出目录
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

Write-Host "🎬 黑客帝国视频下载脚本" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Green
Write-Host ""

# 定义要下载的片段
# ⚠️ 请将下面的 URL 替换为你在 YouTube 找到的实际视频链接
$clips = @(
    @{
        Name = "bullet_time"
        URL = "https://www.youtube.com/watch?v=REPLACE_ME"  # 替换为实际 URL
        Description = "子弹时间场景"
    },
    @{
        Name = "lobby_fight"
        URL = "https://www.youtube.com/watch?v=REPLACE_ME"  # 替换为实际 URL
        Description = "大厅枪战场景"
    },
    @{
        Name = "subway_fight"
        URL = "https://www.youtube.com/watch?v=REPLACE_ME"  # 替换为实际 URL
        Description = "地铁战斗场景"
    }
)

# 下载每个片段
$success = 0
$failed = 0

foreach ($clip in $clips) {
    Write-Host "📥 下载: $($clip.Description)" -ForegroundColor Cyan
    Write-Host "   文件名: $($clip.Name).mp4"
    Write-Host "   URL: $($clip.URL)"
    
    if ($clip.URL -match "REPLACE_ME") {
        Write-Host "   ⚠️  跳过 - 请先替换实际的 YouTube URL" -ForegroundColor Yellow
        $failed++
        Write-Host ""
        continue
    }
    
    try {
        # 下载视频（720p MP4 格式）
        python $ytdlpScript $clip.URL `
            --output-dir $outputDir `
            -t "$($clip.Name).%(ext)s" `
            --quality "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]"
        
        Write-Host "   ✅ 下载成功!" -ForegroundColor Green
        $success++
    }
    catch {
        Write-Host "   ❌ 下载失败: $_" -ForegroundColor Red
        $failed++
    }
    
    Write-Host ""
}

# 总结
Write-Host "================================" -ForegroundColor Green
Write-Host "下载完成!" -ForegroundColor Green
Write-Host "成功: $success 个" -ForegroundColor Green
Write-Host "失败: $failed 个" -ForegroundColor $(if($failed -gt 0){"Red"}else{"Green"})
Write-Host ""

if ($success -gt 0) {
    Write-Host "✨ 视频已保存到: $outputDir" -ForegroundColor Cyan
    Write-Host "📖 下一步: 查看 INTEGRATION_GUIDE.md 了解如何集成到项目中" -ForegroundColor Cyan
}

# 列出已下载的文件
$files = Get-ChildItem -Path $outputDir -Filter "*.mp4" -ErrorAction SilentlyContinue
if ($files) {
    Write-Host ""
    Write-Host "已下载的文件:" -ForegroundColor Yellow
    foreach ($file in $files) {
        $sizeMB = [math]::Round($file.Length / 1MB, 2)
        Write-Host "  - $($file.Name) ($sizeMB MB)" -ForegroundColor Gray
    }
}
