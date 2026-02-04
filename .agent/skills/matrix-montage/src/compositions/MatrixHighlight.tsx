import React from 'react';
import {
    AbsoluteFill,
    Sequence,
    Video,
    staticFile,
    useVideoConfig,
    useCurrentFrame,
    interpolate,
} from 'remotion';
import { MatrixRain } from '../components/MatrixRain';
import { GlitchText } from '../components/GlitchText';
import { Subtitle } from '../components/Subtitle';

/**
 * 黑客帝国高燃短视频 - 带平滑转场和中文字幕
 */
export const MatrixHighlight: React.FC = () => {
    const { fps } = useVideoConfig();

    // 转场时长（帧数）
    const transitionDuration = 15; // 0.5秒

    return (
        <AbsoluteFill style={{ backgroundColor: '#000' }}>
            {/* 场景 1: 开场标题 (0-2秒) */}
            <Sequence from={0} durationInFrames={fps * 2}>
                <MatrixRain />
                <AbsoluteFill
                    style={{
                        backgroundColor: 'rgba(0, 0, 0, 0.7)',
                        justifyContent: 'center',
                        alignItems: 'center',
                    }}
                >
                    <GlitchText text="THE MATRIX" />
                </AbsoluteFill>
            </Sequence>

            {/* 场景 2: 视频片段 1 (2-7秒) - 带淡入淡出 */}
            <Sequence from={fps * 2} durationInFrames={fps * 5}>
                <VideoWithFade
                    src="videos/clip_1.mp4"
                    subtitle="欢迎来到真实の荒漠"
                    transitionDuration={transitionDuration}
                />
            </Sequence>

            {/* 场景 3: 视频片段 2 (7-12秒) - 带淡入淡出 */}
            <Sequence from={fps * 7} durationInFrames={fps * 5}>
                <VideoWithFade
                    src="videos/clip_2.mp4"
                    subtitle="命运并非由他人掌控"
                    transitionDuration={transitionDuration}
                />
            </Sequence>

            {/* 场景 4: 视频片段 3 (12-17秒) - 带淡入淡出 */}
            <Sequence from={fps * 12} durationInFrames={fps * 5}>
                <VideoWithFade
                    src="videos/clip_3.mp4"
                    subtitle="知道和走过是两回事"
                    transitionDuration={transitionDuration}
                />
            </Sequence>

            {/* 场景 5: 视频片段 4 (17-22秒) - 跳过前10秒 + 淡入淡出 */}
            <Sequence from={fps * 17} durationInFrames={fps * 5}>
                <VideoWithFade
                    src="videos/clip_4.mp4"
                    subtitle="别想着跳过去，试着知道你能"
                    startFrom={fps * 10} // 从第10秒开始播放
                    transitionDuration={transitionDuration}
                />
            </Sequence>

            {/* 场景 6: 结尾 (22-25秒) */}
            <Sequence from={fps * 22} durationInFrames={fps * 3}>
                <MatrixRain />
                <AbsoluteFill
                    style={{
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        justifyContent: 'center',
                        alignItems: 'center',
                        flexDirection: 'column',
                        gap: 40,
                    }}
                >
                    <GlitchText text="FREE YOUR MIND" />
                    <div
                        style={{
                            fontSize: 38,
                            color: '#00FF41',
                            fontFamily: 'Arial, "Microsoft YaHei", sans-serif',
                            opacity: 0.9,
                            textShadow: '0 0 20px #00FF41',
                        }}
                    >
                        解放你的思想
                    </div>
                </AbsoluteFill>
            </Sequence>
        </AbsoluteFill>
    );
};

/**
 * 带淡入淡出效果的视频组件
 */
const VideoWithFade: React.FC<{
    src: string;
    subtitle: string;
    transitionDuration: number;
    startFrom?: number;
}> = ({ src, subtitle, transitionDuration, startFrom }) => {
    const frame = useCurrentFrame();
    const { durationInFrames } = useVideoConfig();

    // 淡入淡出透明度
    const opacity = interpolate(
        frame,
        [
            0,
            transitionDuration,
            durationInFrames - transitionDuration,
            durationInFrames,
        ],
        [0, 1, 1, 0],
        {
            extrapolateLeft: 'clamp',
            extrapolateRight: 'clamp',
        }
    );

    return (
        <AbsoluteFill style={{ opacity }}>
            <Video
                src={staticFile(src)}
                startFrom={startFrom}
                style={{
                    width: '100%',
                    height: '100%',
                    objectFit: 'cover',
                }}
            />
            <Subtitle text={subtitle} />
        </AbsoluteFill>
    );
};
