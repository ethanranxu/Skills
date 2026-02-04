# 视频片段集成指南

将下载的黑客帝国片段集成到 Remotion 项目中。

## 📂 准备工作

确保视频文件已下载到 `public/videos/` 目录：

```
matrix-montage/
├── public/
│   └── videos/
│       ├── bullet_time.mp4
│       ├── lobby_fight.mp4
│       └── subway_fight.mp4
```

## 🎬 基础集成

### 1. 替换单个场景

编辑 `src/compositions/MatrixMontage.tsx`，找到你想替换的场景。

**示例：替换场景2 为子弹时间视频**

```tsx
import {Video, staticFile} from 'remotion';

// 原来的场景 2（文字）
<Sequence from={fps * 3} durationInFrames={fps * 4}>
  <Transition direction="left">
    <AbsoluteFill style={{...}}>
      <GlitchText text="WAKE UP" color="#FF0000" />
    </AbsoluteFill>
  </Transition>
</Sequence>

// 替换为视频
<Sequence from={fps * 3} durationInFrames={fps * 4}>
  <Transition direction="left">
    <Video 
      src={staticFile('videos/bullet_time.mp4')} 
      style={{width: '100%', height: '100%', objectFit: 'cover'}}
    />
  </Transition>
</Sequence>
```

### 2. 添加淡入淡出效果

```tsx
import {interpolate} from 'remotion';

<Sequence from={90} durationInFrames={120}>
  {() => {
    const frame = useCurrentFrame();
    const opacity = interpolate(
      frame,
      [0, 15, 105, 120],
      [0, 1, 1, 0]
    );
    
    return (
      <Video 
        src={staticFile('videos/bullet_time.mp4')}
        style={{opacity, width: '100%', height: '100%', objectFit: 'cover'}}
      />
    );
  }}
</Sequence>
```

## 🎨 完整示例：混合视频和特效

创建一个带视频片段的新组合：

```tsx
import React from 'react';
import {
  AbsoluteFill,
  Sequence,
  Video,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
} from 'remotion';
import {MatrixRain} from '../components/MatrixRain';
import {GlitchText} from '../components/GlitchText';

export const MatrixMontageWithVideo: React.FC = () => {
  const {fps} = useVideoConfig();

  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      {/* 背景数字雨 - 可选 */}
      <MatrixRain />

      {/* 场景 1: 开场标题 */}
      <Sequence from={0} durationInFrames={fps * 2}>
        <AbsoluteFill style={{
          backgroundColor: 'rgba(0, 0, 0, 0.8)',
          justifyContent: 'center',
          alignItems: 'center',
        }}>
          <GlitchText text="THE MATRIX" />
        </AbsoluteFill>
      </Sequence>

      {/* 场景 2: 子弹时间视频 */}
      <Sequence from={fps * 2} durationInFrames={fps * 5}>
        <Video 
          src={staticFile('videos/bullet_time.mp4')}
          style={{width: '100%', height: '100%', objectFit: 'cover'}}
        />
      </Sequence>

      {/* 场景 3: 大厅枪战 */}
      <Sequence from={fps * 7} durationInFrames={fps * 5}>
        <Video 
          src={staticFile('videos/lobby_fight.mp4')}
          style={{width: '100%', height: '100%', objectFit: 'cover'}}
        />
      </Sequence>

      {/* 场景 4: 地铁战斗 */}
      <Sequence from={fps * 12} durationInFrames={fps * 5}>
        <Video 
          src={staticFile('videos/subway_fight.mp4')}
          style={{width: '100%', height: '100%', objectFit: 'cover'}}
        />
      </Sequence>

      {/* 场景 5: 结尾文字 */}
      <Sequence from={fps * 17} durationInFrames={fps * 3}>
        <AbsoluteFill style={{
          backgroundColor: 'rgba(0, 0, 0, 0.9)',
          justifyContent: 'center',
          alignItems: 'center',
        }}>
          <GlitchText text="FREE YOUR MIND" />
        </AbsoluteFill>
      </Sequence>
    </AbsoluteFill>
  );
};
```

### 注册新组合

在 `src/index.tsx` 中添加：

```tsx
<Composition
  id="MatrixMontageWithVideo"
  component={MatrixMontageWithVideo}
  durationInFrames={600}  // 20秒
  fps={30}
  width={1920}
  height={1080}
/>
```

## 🎯 高级技巧

### 1. 视频速度控制

```tsx
<Video 
  src={staticFile('videos/bullet_time.mp4')}
  playbackRate={0.5}  // 慢动作
/>
```

### 2. 播放特定片段

```tsx
<Video 
  src={staticFile('videos/long_video.mp4')}
  startFrom={60}   // 从第 60 帧开始
  endAt={180}      // 到第 180 帧结束
/>
```

### 3. 添加覆盖效果

```tsx
<Sequence from={90} durationInFrames={120}>
  <AbsoluteFill>
    {/* 视频 */}
    <Video src={staticFile('videos/clip.mp4')} />
    
    {/* 绿色滤镜覆盖 */}
    <AbsoluteFill style={{
      backgroundColor: 'rgba(0, 255, 65, 0.1)',
      mixBlendMode: 'overlay',
    }} />
    
    {/* 文字叠加 */}
    <AbsoluteFill style={{
      justifyContent: 'flex-end',
      alignItems: 'center',
      padding: 40,
    }}>
      <div style={{
        fontSize: 40,
        color: '#00FF41',
        textShadow: '0 0 20px #00FF41',
      }}>
        BULLET TIME
      </div>
    </AbsoluteFill>
  </AbsoluteFill>
</Sequence>
```

### 4. 视频转场混合

```tsx
<Sequence from={180} durationInFrames={120}>
  {() => {
    const frame = useCurrentFrame();
    
    // 前一个视频淡出
    const video1Opacity = interpolate(frame, [0, 15], [1, 0]);
    // 后一个视频淡入
    const video2Opacity = interpolate(frame, [0, 15], [0, 1]);
    
    return (
      <AbsoluteFill>
        <Video 
          src={staticFile('videos/clip1.mp4')}
          style={{opacity: video1Opacity}}
        />
        <Video 
          src={staticFile('videos/clip2.mp4')}
          style={{opacity: video2Opacity}}
        />
      </AbsoluteFill>
    );
  }}
</Sequence>
```

## 🔊 添加音频

### 背景音乐

```tsx
import {Audio} from 'remotion';

<Audio 
  src={staticFile('audio/epic_music.mp3')} 
  volume={0.3}
/>
```

### 音效同步

```tsx
<Sequence from={fps * 2}>
  <Audio 
    src={staticFile('audio/whoosh.mp3')} 
    volume={1}
  />
</Sequence>
```

## ✅ 快速检查清单

集成视频后确认：
- [ ] 视频文件路径正确
- [ ] 视频可以在预览中播放
- [ ] 时长设置合理
- [ ] 转场效果流畅
- [ ] 没有空白帧或卡顿

## 🎬 预览和渲染

### 预览
刷新浏览器查看效果（应该自动热重载）

### 渲染
```bash
npm run build
```

输出：`out/matrix-montage.mp4`

## 💡 故障排查

### 视频无法播放
- 确认文件在 `public/videos/` 目录
- 检查文件格式是否为 MP4
- 尝试用播放器打开视频文件

### 视频卡顿
- 降低视频分辨率（720p 推荐）
- 压缩视频文件
- 减少同时播放的视频数量

### 时长不匹配
- 使用 `startFrom` 和 `endAt` 裁剪
- 调整 `durationInFrames` 匹配视频长度
