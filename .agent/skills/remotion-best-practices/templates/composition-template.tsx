import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from 'remotion';
import { z } from 'zod';

/**
 * 定义组合参数的 schema
 * 用于类型安全和运行时验证
 */
export const myCompSchema = z.object({
    title: z.string(),
    backgroundColor: z.string().default('#000'),
    accentColor: z.string().default('#FF6B6B'),
});

/**
 * 组合模板示例
 * 展示如何创建可配置的、类型安全的 Remotion 组合
 */
export const CompositionTemplate: React.FC<z.infer<typeof myCompSchema>> = ({
    title,
    backgroundColor,
    accentColor,
}) => {
    const frame = useCurrentFrame();
    const { durationInFrames, fps } = useVideoConfig();

    // 入场动画 (0-1秒)
    const entryProgress = interpolate(frame, [0, fps], [0, 1], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
    });

    // 出场动画 (最后1秒)
    const exitProgress = interpolate(
        frame,
        [durationInFrames - fps, durationInFrames],
        [0, 1],
        {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        }
    );

    // 组合透明度
    const opacity = 1 - exitProgress;
    const scale = 0.8 + entryProgress * 0.2;

    return (
        <AbsoluteFill
            style={{
                backgroundColor,
                justifyContent: 'center',
                alignItems: 'center',
                opacity,
            }}
        >
            <div
                style={{
                    fontSize: 80,
                    fontWeight: 'bold',
                    color: accentColor,
                    transform: `scale(${scale})`,
                    textAlign: 'center',
                    padding: '0 40px',
                }}
            >
                {title}
            </div>
        </AbsoluteFill>
    );
};
