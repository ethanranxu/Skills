import {
    AbsoluteFill,
    Audio,
    interpolate,
    staticFile,
    useCurrentFrame,
    useVideoConfig,
} from 'remotion';

/**
 * 音频同步示例
 * 展示如何在视频中添加音频并实现淡入淡出效果
 */
export const AudioSync: React.FC = () => {
    const frame = useCurrentFrame();
    const { durationInFrames } = useVideoConfig();

    // 音量淡入淡出
    const volume = interpolate(
        frame,
        [0, 30, durationInFrames - 30, durationInFrames],
        [0, 1, 1, 0],
        {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        }
    );

    // 可视化音频波形（模拟）
    const waveAmplitude = Math.sin(frame / 5) * 50;

    return (
        <AbsoluteFill
            style={{
                backgroundColor: '#000',
                justifyContent: 'center',
                alignItems: 'center',
            }}
        >
            {/* 背景音乐 */}
            <Audio src={staticFile('music.mp3')} volume={volume} />

            {/* 可视化效果 */}
            <div
                style={{
                    width: 400,
                    height: 100,
                    backgroundColor: '#FF6B6B',
                    transform: `scaleY(${1 + waveAmplitude / 100})`,
                    borderRadius: 10,
                }}
            />
        </AbsoluteFill>
    );
};
