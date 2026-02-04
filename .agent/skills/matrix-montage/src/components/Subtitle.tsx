import React from 'react';
import { AbsoluteFill, useCurrentFrame, interpolate } from 'remotion';

interface SubtitleProps {
    text: string;
    position?: 'top' | 'bottom' | 'center';
    fadeInOut?: boolean;
}

/**
 * 字幕组件 - 带淡入淡出效果
 */
export const Subtitle: React.FC<SubtitleProps> = ({
    text,
    position = 'bottom',
    fadeInOut = true,
}) => {
    const frame = useCurrentFrame();

    // 淡入淡出效果
    const opacity = fadeInOut
        ? interpolate(frame, [0, 10, 50, 60], [0, 1, 1, 0], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        })
        : 1;

    return (
        <AbsoluteFill
            style={{
                justifyContent:
                    position === 'top'
                        ? 'flex-start'
                        : position === 'center'
                            ? 'center'
                            : 'flex-end',
                alignItems: 'center',
                padding: position === 'bottom' ? '0 0 80px 0' : '80px 0 0 0',
                pointerEvents: 'none',
            }}
        >
            <div
                style={{
                    fontSize: 42,
                    fontWeight: 'bold',
                    color: '#FFFFFF',
                    textShadow: `
            2px 2px 4px rgba(0, 0, 0, 0.9),
            0 0 10px rgba(0, 255, 65, 0.5)
          `,
                    backgroundColor: 'rgba(0, 0, 0, 0.7)',
                    padding: '15px 40px',
                    borderRadius: 8,
                    opacity,
                    textAlign: 'center',
                    maxWidth: '80%',
                    fontFamily: 'Arial, "Microsoft YaHei", sans-serif',
                }}
            >
                {text}
            </div>
        </AbsoluteFill>
    );
};
