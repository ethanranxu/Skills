import React from 'react';
import {
    AbsoluteFill,
    interpolate,
    useCurrentFrame,
    useVideoConfig,
} from 'remotion';

interface TransitionProps {
    direction?: 'left' | 'right' | 'up' | 'down';
    type?: 'slide' | 'fade' | 'zoom';
}

/**
 * 转场效果组件
 */
export const Transition: React.FC<React.PropsWithChildren<TransitionProps>> = ({
    children,
    direction = 'left',
    type = 'slide',
}) => {
    const frame = useCurrentFrame();
    const { width, height } = useVideoConfig();

    let transform = '';
    let opacity = 1;

    if (type === 'slide') {
        const progress = interpolate(frame, [0, 15], [1, 0], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        });

        switch (direction) {
            case 'left':
                transform = `translateX(${progress * width}px)`;
                break;
            case 'right':
                transform = `translateX(${-progress * width}px)`;
                break;
            case 'up':
                transform = `translateY(${progress * height}px)`;
                break;
            case 'down':
                transform = `translateY(${-progress * height}px)`;
                break;
        }
    } else if (type === 'fade') {
        opacity = interpolate(frame, [0, 15], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        });
    } else if (type === 'zoom') {
        const scale = interpolate(frame, [0, 15], [0, 1], {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        });
        transform = `scale(${scale})`;
        opacity = scale;
    }

    return (
        <AbsoluteFill style={{ transform, opacity }}>
            {children}
        </AbsoluteFill>
    );
};
