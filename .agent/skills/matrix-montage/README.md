# 黑客帝国高燃短视频

使用 Remotion 创建的黑客帝国风格动画短视频。

## 功能特性

- 🎬 **数字雨背景** - 经典的 Matrix 代码雨效果
- ✨ **故障文字** - Glitch 风格的文字动画
- 🎭 **多场景转场** - 滑动、淡入淡出、缩放效果
- 🎨 **经典元素** - Red Pill/Blue Pill、There is no spoon 等

## 视频结构

1. **开场** (0-3秒) - "THE MATRIX" 标题
2. **场景1** (3-7秒) - "WAKE UP" 提示
3. **场景2** (7-11秒) - 红蓝药丸选择
4. **场景3** (11-15秒) - "THERE IS NO SPOON"
5. **结尾** (15-18秒) - "FREE YOUR MIND"

## 运行项目

### 预览视频
```bash
npm start
```

### 渲染视频
```bash
npm run build
```

输出文件：`out/matrix-montage.mp4`

## 自定义

你可以修改以下文件来自定义视频：

- `src/compositions/MatrixMontage.tsx` - 主视频组合和场景
- `src/components/GlitchText.tsx` - 文字效果
- `src/components/MatrixRain.tsx` - 数字雨背景
- `src/components/Transition.tsx` - 转场效果

## 添加视频片段

1. 将视频文件放入 `public/videos/` 目录
2. 在组合中使用 `<Video>` 组件：

```tsx
import {Video, staticFile} from 'remotion';

<Video src={staticFile('videos/clip1.mp4')} />
```

## 技术栈

- **Remotion** - 可编程视频创建
- **React** - UI 组件
- **TypeScript** - 类型安全
