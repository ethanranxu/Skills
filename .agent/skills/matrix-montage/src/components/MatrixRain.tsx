import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';

/**
 * 黑客帝国风格的数字雨背景
 */
export const MatrixRain: React.FC = () => {
    const frame = useCurrentFrame();

    // 生成随机字符
    const chars = 'ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789';

    const columns = 40;
    const fontSize = 20;

    return (
        <AbsoluteFill
            style={{
                backgroundColor: '#000',
                overflow: 'hidden',
            }}
        >
            {Array.from({ length: columns }).map((_, i) => {
                const speed = 2 + (i % 3);
                const offset = (frame * speed + i * 50) % 1200;
                const char = chars[Math.floor((frame + i) / 10) % chars.length];

                return (
                    <div
                        key={i}
                        style={{
                            position: 'absolute',
                            left: `${(i / columns) * 100}%`,
                            top: offset - 100,
                            color: i % 5 === 0 ? '#00FF41' : '#008F11',
                            fontSize,
                            fontFamily: 'monospace',
                            opacity: i % 5 === 0 ? 1 : 0.5,
                            textShadow: '0 0 8px #00FF41',
                        }}
                    >
                        {char}
                    </div>
                );
            })}
        </AbsoluteFill>
    );
};
