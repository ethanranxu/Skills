# 使用指南：下载视频并集成到项目

## 第一步：下载黑客帝国视频片段

### 方法 1：使用 YouTube 搜索

在 YouTube 搜索以下关键词找到高质量片段：
- "The Matrix bullet time 4k"
- "The Matrix red pill blue pill scene"  
- "The Matrix Neo vs Smith fight"
- "The Matrix there is no spoon"

### 方法 2：使用 yt-dlp 下载

找到视频后，使用以下命令下载（替换 VIDEO_URL）：

```bash
# 下载到项目的 public/videos 目录
python ../yt-dlp/scripts/download_video.py "VIDEO_URL" --output-dir ./public/videos

# 指定文件名
python ../yt-dlp/scripts/download_video.py "VIDEO_URL" --output-dir ./public/videos -t "bullet_time.%(ext)s"

# 下载最佳质量（推荐）
python ../yt-dlp/scripts/download_video.py "VIDEO_URL" --output-dir ./public/videos --quality "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]"
```

## 第二步：集成视频到 Remotion

### 1. 确认视频文件已下载到 `public/videos/` 目录

```
matrix-montage/
├── public/
│   └── videos/
│       ├── bullet_time.mp4
│       ├── red_pill.mp4
│       └── fight_scene.mp4
```

### 2. 在组合中使用视频

编辑 `src/compositions/MatrixMontage.tsx`，添加视频片段：

```tsx
import {Video, staticFile} from 'remotion';

// 在适当的 Sequence 中添加
<Sequence from={30} durationInFrames={90}>
  <AbsoluteFill>
    <Video src={staticFile('videos/bullet_time.mp4')} />
  </AbsoluteFill>
</Sequence>
```

### 3. 视频效果增强

#### 添加淡入淡出

```tsx
const opacity = interpolate(
  frame,
  [0, 15, 75, 90],
  [0, 1, 1, 0]
);

<Video 
  src={staticFile('videos/clip.mp4')} 
  style={{opacity}}
/>
```

#### 裁剪和缩放

```tsx
<Video 
  src={staticFile('videos/clip.mp4')} 
  style={{
    transform: 'scale(1.2)',
    objectFit: 'cover'
  }}
/>
```

#### 指定播放片段

```tsx
<Video 
  src={staticFile('videos/clip.mp4')} 
  startFrom={60}  // 从60帧开始
  endAt={180}     // 到180帧结束
/>
```

## 第三步：添加背景音乐

### 下载背景音乐

```bash
# 下载音频（比如一些史诗音乐）
python ../yt-dlp/scripts/download_video.py "MUSIC_URL" --extract-audio --audio-format mp3 --output-dir ./public/audio
```

### 在组合中使用

```tsx
import {Audio, staticFile} from 'remotion';

<Audio src={staticFile('audio/epic_music.mp3')} volume={0.3} />
```

## 第四步：预览和渲染

### 启动预览

```bash
npm start
```

浏览器会自动打开，你可以实时预览效果。

### 渲染最终视频

```bash
# 渲染完整视频
npm run build

# 渲染指定帧范围（测试用）
npx remotion render src/index.ts MatrixMontage out/test.mp4 --frames=0-90

# 高质量渲染
npx remotion render src/index.ts MatrixMontage out/matrix-hq.mp4 --quality=100
```

## 完整示例：5个场景的视频组合

```tsx
export const MatrixMontage: React.FC = () => {
  const {fps} = useVideoConfig();

  return (
    <AbsoluteFill>
      {/* 背景音乐 */}
      <Audio src={staticFile('audio/epic.mp3')} volume={0.3} />
      
      {/* 开场：数字雨 + 标题 (0-90帧) */}
      <Sequence from={0} durationInFrames={90}>
        <MatrixRain />
        <GlitchText text="THE MATRIX" />
      </Sequence>

      {/* 片段1：红蓝药丸场景 (90-210帧) */}
      <Sequence from={90} durationInFrames={120}>
        <Video src={staticFile('videos/red_pill.mp4')} />
      </Sequence>

      {/* 片段2：子弹时间 (210-330帧) */}
      <Sequence from={210} durationInFrames={120}>
        <Transition direction="left">
          <Video src={staticFile('videos/bullet_time.mp4')} />
        </Transition>
      </Sequence>

      {/* 片段3：战斗场景 (330-450帧) */}
      <Sequence from={330} durationInFrames={120}>
        <Transition type="zoom">
          <Video src={staticFile('videos/fight.mp4')} />
        </Transition>
      </Sequence>

      {/* 结尾：文字效果 (450-540帧) */}
      <Sequence from={450} durationInFrames={90}>
        <MatrixRain />
        <GlitchText text="FREE YOUR MIND" />
      </Sequence>
    </AbsoluteFill>
  );
};
```

## 优化建议

1. **视频压缩**：下载的视频可能很大，建议使用 MP4 格式和合理的分辨率
2. **时长控制**：每个片段3-5秒最佳，总时长15-30秒
3. **转场节奏**：转场时间15-20帧（0.5-0.7秒）
4. **音频混合**：背景音乐音量0.2-0.4，音效音量0.6-1.0

## 问题排查

### 视频无法播放
- 确认视频文件在 `public/videos/` 目录
- 检查文件名是否正确
- 尝试转换为 MP4 格式

### 渲染失败
- 检查视频编解码器（推荐 H.264）
- 减小视频分辨率
- 确保所有资源文件存在
