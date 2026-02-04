import React from 'react';
import {
    AbsoluteFill,
    interpolate,
    spring,
    useCurrentFrame,
    useVideoConfig,
} from 'remotion';

interface GlitchTextProps {
    text: string;
    color?: string;
}

/**
 * 黑客帝国风格的故障文字效果
 */
export const GlitchText: React.FC<GlitchTextProps> = ({
    text,
    color = '#00FF41',
}) => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();

    // 入场弹簧动画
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

    // 故障效果
    const glitchOffset = Math.sin(frame * 0.5) * 3;
    const randomGlitch = frame % 20 === 0 ? Math.random() * 10 - 5 : 0;

    return (
        <div
            style={{
                fontSize: 120,
                fontWeight: 'bold',
                color,
                textShadow: `
          ${glitchOffset}px 0 #FF0000,
          ${-glitchOffset}px 0 #00FFFF,
          0 0 20px ${color}
        `,
                transform: `scale(${scale}) translateX(${randomGlitch}px)`,
                fontFamily: 'monospace',
                letterSpacing: '0.1em',
            }}
        >
            {text}
        </div>
    );
};
