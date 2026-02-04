---
name: remotion-best-practices
description: Remotion 视频编程最佳实践。用于创建可编程视频、动画和动态内容。涵盖性能优化、组件设计、渲染策略、音频处理等核心概念。适用于开发基于 React 的视频生成项目。
---

# Remotion 最佳实践 Skill

使用 Remotion 创建可编程视频内容的最佳实践和设计模式。

## 核心概念

### 项目结构

推荐的 Remotion 项目结构：

```
my-video/
├── public/
│   ├── assets/          # 静态资源（图片、视频等）
│   └── fonts/           # 自定义字体
├── src/
│   ├── compositions/    # 视频组合定义
│   ├── components/      # 可复用的视频组件
│   ├── hooks/           # 自定义 hooks
│   ├── utils/           # 工具函数
│   └── Root.tsx         # 入口文件
├── remotion.config.ts   # Remotion 配置
└── package.json
```

### 关键原则

1. **所有内容都是 React 组件**
2. **使用 `useCurrentFrame()` 驱动动画**
3. **保持组件纯函数，避免副作用**
4. **优先使用 CSS 而非 Canvas（性能更好）**
5. **合理使用 `<Sequence>` 组织时间线**

## 性能优化

### 1. 图片和资源优化

```tsx
import {Img, staticFile} from 'remotion';

// ✅ 推荐：使用 staticFile
<Img src={staticFile('image.png')} />

// ❌ 避免：直接使用相对路径
<img src="/image.png" />

// ✅ 预加载关键资源
import {prefetch} from 'remotion';
prefetch(staticFile('heavy-video.mp4'));
```

### 2. 使用 `delayRender` 处理异步资源

```tsx
import {continueRender, delayRender} from 'remotion';
import {useEffect, useState} from 'react';

export const AsyncComponent: React.FC = () => {
  const [handle] = useState(() => delayRender());
  const [data, setData] = useState(null);

  useEffect(() => {
    fetchData()
      .then((result) => {
        setData(result);
        continueRender(handle);
      })
      .catch((err) => {
        console.error(err);
        continueRender(handle);
      });
  }, [handle]);

  if (!data) {
    return null;
  }

  return <div>{/* 渲染内容 */}</div>;
};
```

### 3. 避免昂贵的计算

```tsx
import {useMemo} from 'react';
import {useCurrentFrame} from 'remotion';

const MyComponent = () => {
  const frame = useCurrentFrame();
  
  // ✅ 推荐：缓存昂贵计算
  const expensiveValue = useMemo(() => {
    return complexCalculation(frame);
  }, [frame]);

  // ❌ 避免：每帧重新计算
  const badValue = complexCalculation(frame);
};
```

### 4. 优化重渲染

```tsx
import {AbsoluteFill} from 'remotion';

// ✅ 推荐：使用 React.memo 避免不必要的重渲染
const HeavyComponent = React.memo(({data}: {data: string}) => {
  return <AbsoluteFill>{data}</AbsoluteFill>;
});

// ✅ 推荐：将静态内容提取到组件外
const STATIC_CONFIG = {
  color: '#FF0000',
  fontSize: 48,
};
```

## 动画最佳实践

### 1. 使用 `interpolate` 创建流畅动画

```tsx
import {interpolate, useCurrentFrame} from 'remotion';
import {spring} from 'remotion';

const AnimatedComponent = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  // 线性插值
  const opacity = interpolate(frame, [0, 30], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  // 弹簧动画
  const scale = spring({
    frame,
    fps,
    from: 0,
    to: 1,
    config: {
      damping: 100,
      stiffness: 200,
    },
  });

  return (
    <div style={{opacity, transform: `scale(${scale})`}}>
      内容
    </div>
  );
};
```

### 2. 缓动函数

```tsx
import {Easing, interpolate} from 'remotion';

const smoothMove = interpolate(
  frame,
  [0, 60],
  [0, 1000],
  {
    easing: Easing.bezier(0.8, 0.22, 0.96, 0.65),
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  }
);
```

### 3. 关键帧模式

```tsx
const keyframes = [
  {frame: 0, value: 0},
  {frame: 30, value: 100},
  {frame: 60, value: 50},
  {frame: 90, value: 200},
];

const animatedValue = interpolate(
  frame,
  keyframes.map(k => k.frame),
  keyframes.map(k => k.value),
);
```

## 组件设计模式

### 1. 使用 `<Sequence>` 组织时间线

```tsx
import {Sequence, useVideoConfig} from 'remotion';

export const MyVideo = () => {
  const {fps} = useVideoConfig();

  return (
    <>
      <Sequence from={0} durationInFrames={fps * 2}>
        <Scene1 />
      </Sequence>
      <Sequence from={fps * 2} durationInFrames={fps * 3}>
        <Scene2 />
      </Sequence>
      <Sequence from={fps * 5}>
        <Scene3 />
      </Sequence>
    </>
  );
};
```

### 2. 创建可配置的组件

```tsx
export interface TitleCardProps {
  title: string;
  subtitle?: string;
  backgroundColor?: string;
  durationInFrames?: number;
}

export const TitleCard: React.FC<TitleCardProps> = ({
  title,
  subtitle,
  backgroundColor = '#000',
  durationInFrames = 90,
}) => {
  const frame = useCurrentFrame();
  
  const opacity = interpolate(
    frame,
    [0, 15, durationInFrames - 15, durationInFrames],
    [0, 1, 1, 0],
  );

  return (
    <AbsoluteFill style={{backgroundColor, opacity}}>
      <h1>{title}</h1>
      {subtitle && <h2>{subtitle}</h2>}
    </AbsoluteFill>
  );
};
```

### 3. 使用组合模式

```tsx
// 注册多个组合以便快速预览和渲染
import {Composition} from 'remotion';

export const RemotionRoot = () => {
  return (
    <>
      <Composition
        id="Main"
        component={MainVideo}
        durationInFrames={600}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="Intro"
        component={IntroScene}
        durationInFrames={90}
        fps={30}
        width={1920}
        height={1080}
      />
      <Composition
        id="Outro"
        component={OutroScene}
        durationInFrames={120}
        fps={30}
        width={1920}
        height={1080}
      />
    </>
  );
};
```

## 音频处理

### 1. 基本音频使用

```tsx
import {Audio, staticFile} from 'remotion';

<Audio src={staticFile('music.mp3')} />

// 控制音量
<Audio src={staticFile('music.mp3')} volume={0.5} />

// 从特定时间开始
<Audio src={staticFile('music.mp3')} startFrom={30} />
```

### 2. 动态音量控制

```tsx
import {Audio, interpolate, useCurrentFrame} from 'remotion';

const AudioWithFade = () => {
  const frame = useCurrentFrame();
  
  const volume = interpolate(
    frame,
    [0, 30, 270, 300],
    [0, 1, 1, 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}
  );

  return (
    <Audio
      src={staticFile('music.mp3')}
      volume={volume}
    />
  );
};
```

### 3. 多音轨混合

```tsx
<>
  <Audio src={staticFile('background-music.mp3')} volume={0.3} />
  <Sequence from={30}>
    <Audio src={staticFile('sound-effect.mp3')} volume={1} />
  </Sequence>
  <Sequence from={60}>
    <Audio src={staticFile('voiceover.mp3')} volume={0.8} />
  </Sequence>
</>
```

## 文字和排版

### 1. 加载自定义字体

```tsx
// remotion.config.ts
import {Config} from '@remotion/cli/config';

Config.overrideWebpackConfig((currentConfiguration) => {
  return {
    ...currentConfiguration,
    module: {
      ...currentConfiguration.module,
      rules: [
        ...(currentConfiguration.module?.rules || []),
        {
          test: /\.(woff|woff2|ttf|otf)$/,
          use: ['file-loader'],
        },
      ],
    },
  };
});
```

```css
/* src/styles.css */
@font-face {
  font-family: 'Custom Font';
  src: url('../public/fonts/custom-font.woff2') format('woff2');
}
```

### 2. 文字动画

```tsx
const TextReveal = ({text}: {text: string}) => {
  const frame = useCurrentFrame();
  
  const charsToShow = Math.floor(interpolate(
    frame,
    [0, 60],
    [0, text.length],
  ));

  return <div>{text.slice(0, charsToShow)}</div>;
};
```

## 数据驱动视频

### 1. 使用输入参数

```tsx
// 在 Composition 中定义 schema
import {z} from 'zod';

export const myCompSchema = z.object({
  title: z.string(),
  color: z.string(),
  count: z.number(),
});

// 在组件中使用
import {useVideoConfig} from 'remotion';

const MyComp = () => {
  const {props} = useVideoConfig();
  // props 会根据 schema 进行类型检查
  
  return <div>{props.title}</div>;
};
```

### 2. 从外部数据生成视频

```tsx
// 从 JSON 文件读取数据
import data from './data.json';

export const DataDrivenVideo = () => {
  return (
    <>
      {data.items.map((item, index) => (
        <Sequence
          key={item.id}
          from={index * 90}
          durationInFrames={90}
        >
          <ItemCard data={item} />
        </Sequence>
      ))}
    </>
  );
};
```

## 渲染和导出

### 1. 本地渲染

```bash
# 开发模式
npm start

# 渲染单个组合
npx remotion render src/index.ts MyComp out/video.mp4

# 渲染指定帧范围
npx remotion render src/index.ts MyComp out/video.mp4 --frames=0-150

# 高质量渲染
npx remotion render src/index.ts MyComp out/video.mp4 --quality=100
```

### 2. 渲染配置

```tsx
// remotion.config.ts
import {Config} from '@remotion/cli/config';

Config.setVideoImageFormat('jpeg');
Config.setPixelFormat('yuv420p');
Config.setCodec('h264');
Config.setCrf(18); // 质量：0-51，越小质量越高
Config.setScale(1); // 缩放因子
```

### 3. 使用 Lambda 渲染（云端）

```bash
# 安装 Lambda 包
npm i @remotion/lambda

# 部署函数
npx remotion lambda deploy

# 云端渲染
npx remotion lambda render <function-name> MyComp
```

## 常见问题和解决方案

### 1. 视频播放卡顿

**原因：**
- 资源过大
- 未优化的动画计算
- 过多的重渲染

**解决：**
- 压缩图片和视频资源
- 使用 `useMemo` 和 `React.memo`
- 启用 `--gl=angle` 渲染选项

### 2. 音视频不同步

**解决：**
```tsx
// 确保音频和视频使用相同的 fps
const {fps} = useVideoConfig();

// 使用帧数而非秒数计算时间
const frameAt2Seconds = fps * 2;
```

### 3. 字体未正确加载

**解决：**
- 使用 `waitForFont` 等待字体加载
```tsx
import {continueRender, delayRender} from 'remotion';

const [handle] = useState(() => delayRender());

useEffect(() => {
  document.fonts.ready.then(() => {
    continueRender(handle);
  });
}, [handle]);
```

## 进阶技巧

### 1. 使用 Three.js 创建 3D 内容

```bash
npm i three @react-three/fiber @remotion/three
```

```tsx
import {ThreeCanvas} from '@remotion/three';

export const ThreeDScene = () => {
  return (
    <ThreeCanvas>
      <ambientLight />
      <mesh>
        <boxGeometry args={[1, 1, 1]} />
        <meshStandardMaterial color="orange" />
      </mesh>
    </ThreeCanvas>
  );
};
```

### 2. 使用 Lottie 动画

```bash
npm i @remotion/lottie
```

```tsx
import {Lottie} from '@remotion/lottie';
import animationData from './animation.json';

<Lottie animationData={animationData} />
```

### 3. 使用 Skia 进行高性能绘图

```bash
npm i @remotion/skia
```

```tsx
import {SkiaCanvas} from '@remotion/skia';

export const SkiaExample = () => {
  return (
    <SkiaCanvas width={1920} height={1080}>
      {(canvas) => {
        const paint = new Paint();
        paint.setColor('#FF0000');
        canvas.drawCircle(960, 540, 100, paint);
      }}
    </SkiaCanvas>
  );
};
```

## 测试

### 单元测试

```tsx
import {render} from '@testing-library/react';
import {Composition} from 'remotion';

test('renders composition', () => {
  const {container} = render(
    <Composition
      id="Test"
      component={MyComponent}
      durationInFrames={100}
      fps={30}
      width={1920}
      height={1080}
    />
  );
  expect(container).toMatchSnapshot();
});
```

## 相关资源

- **官方文档**: https://www.remotion.dev/docs
- **示例项目**: https://github.com/remotion-dev/remotion/tree/main/packages/example
- **Discord 社区**: https://remotion.dev/discord
- **模板集合**: https://www.remotion.dev/templates
- **视频教程**: https://www.youtube.com/c/Remotion

## 检查清单

创建 Remotion 项目时的最佳实践检查清单：

- [ ] 使用 `staticFile()` 引用所有静态资源
- [ ] 所有异步操作都使用 `delayRender/continueRender`
- [ ] 动画使用 `interpolate` 或 `spring`
- [ ] 昂贵计算使用 `useMemo` 缓存
- [ ] 组件使用 `React.memo` 优化
- [ ] 使用 `<Sequence>` 组织时间线
- [ ] 音频使用正确的帧数计算
- [ ] 自定义字体已预加载
- [ ] 配置了合适的渲染参数
- [ ] 测试了不同帧率和分辨率
