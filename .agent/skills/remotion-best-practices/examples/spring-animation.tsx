import { AbsoluteFill, spring, useCurrentFrame, useVideoConfig } from 'remotion';

/**
 * 弹簧动画示例
 * 展示如何使用 spring() 创建自然的弹性动画效果
 */
export const SpringAnimation: React.FC = () => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();

    // 弹簧动画 - 从 0 到 1
    const scale = spring({
        frame,
        fps,
        from: 0,
        to: 1,
        config: {
            damping: 100,
            stiffness: 200,
            mass: 1,
        },
    });

    // 旋转动画
    const rotation = spring({
        frame: frame - 15, // 延迟 15 帧
        fps,
        from: 0,
        to: 360,
        config: {
            damping: 100,
            stiffness: 100,
        },
    });

    return (
        <AbsoluteFill
            style={{
                backgroundColor: '#1a1a1a',
                justifyContent: 'center',
                alignItems: 'center',
            }}
        >
            <div
                style={{
                    width: 200,
                    height: 200,
                    backgroundColor: '#FF6B6B',
                    borderRadius: 20,
                    transform: `scale(${scale}) rotate(${rotation}deg)`,
                    display: 'flex',
                    justifyContent: 'center',
                    alignItems: 'center',
                    fontSize: 40,
                    color: '#fff',
                }}
            >
                Spring!
            </div>
        </AbsoluteFill>
    );
};
