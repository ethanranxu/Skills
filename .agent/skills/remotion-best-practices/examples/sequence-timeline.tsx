import { AbsoluteFill, Sequence, useVideoConfig } from 'remotion';
import { BasicAnimation } from './basic-animation';

/**
 * 序列时间线示例
 * 展示如何使用 <Sequence> 组件组织多个场景
 */
export const SequenceTimeline: React.FC = () => {
    const { fps } = useVideoConfig();

    return (
        <AbsoluteFill>
            {/* 场景 1: 0-2秒 */}
            <Sequence from={0} durationInFrames={fps * 2}>
                <BasicAnimation text="场景 1" />
            </Sequence>

            {/* 场景 2: 2-5秒 */}
            <Sequence from={fps * 2} durationInFrames={fps * 3}>
                <BasicAnimation text="场景 2" />
            </Sequence>

            {/* 场景 3: 5秒-结束 */}
            <Sequence from={fps * 5}>
                <BasicAnimation text="场景 3" />
            </Sequence>
        </AbsoluteFill>
    );
};
