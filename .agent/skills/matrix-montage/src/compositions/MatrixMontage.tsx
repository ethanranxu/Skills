import React from 'react';
import {
    AbsoluteFill,
    Sequence,
    useVideoConfig,
} from 'remotion';
import { MatrixRain } from '../components/MatrixRain';
import { GlitchText } from '../components/GlitchText';
import { Transition } from '../components/Transition';

/**
 * 黑客帝国高燃短视频主组合
 */
export const MatrixMontage: React.FC = () => {
    const { fps } = useVideoConfig();

    // 场景时长（秒）
    const introDuration = 3;
    const scene1Duration = 4;
    const scene2Duration = 4;
    const scene3Duration = 4;
    const outroDuration = 3;

    return (
        <AbsoluteFill style={{ backgroundColor: '#000' }}>
            {/* 背景数字雨效果 - 贯穿整个视频 */}
            <MatrixRain />

            {/* 场景 1: 开场标题 */}
            <Sequence from={0} durationInFrames={fps * introDuration}>
                <Transition type="zoom">
                    <AbsoluteFill
                        style={{
                            backgroundColor: 'rgba(0, 0, 0, 0.7)',
                            justifyContent: 'center',
                            alignItems: 'center',
                        }}
                    >
                        <GlitchText text="THE MATRIX" />
                    </AbsoluteFill>
                </Transition>
            </Sequence>

            {/* 场景 2: "Wake Up" */}
            <Sequence
                from={fps * introDuration}
                durationInFrames={fps * scene1Duration}
            >
                <Transition direction="left">
                    <AbsoluteFill
                        style={{
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            justifyContent: 'center',
                            alignItems: 'center',
                            flexDirection: 'column',
                            gap: 40,
                        }}
                    >
                        <GlitchText text="WAKE UP" color="#FF0000" />
                        <div
                            style={{
                                fontSize: 40,
                                color: '#00FF41',
                                fontFamily: 'monospace',
                                textAlign: 'center',
                            }}
                        >
                            Follow the white rabbit...
                        </div>
                    </AbsoluteFill>
                </Transition>
            </Sequence>

            {/* 场景 3: "Red Pill / Blue Pill" */}
            <Sequence
                from={fps * (introDuration + scene1Duration)}
                durationInFrames={fps * scene2Duration}
            >
                <Transition direction="right">
                    <AbsoluteFill
                        style={{
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            justifyContent: 'center',
                            alignItems: 'center',
                            flexDirection: 'column',
                            gap: 60,
                        }}
                    >
                        <div
                            style={{
                                fontSize: 60,
                                color: '#00FF41',
                                fontFamily: 'monospace',
                            }}
                        >
                            What is real?
                        </div>
                        <div
                            style={{
                                display: 'flex',
                                gap: 100,
                            }}
                        >
                            <div
                                style={{
                                    width: 120,
                                    height: 120,
                                    borderRadius: '50%',
                                    backgroundColor: '#FF0000',
                                    boxShadow: '0 0 40px #FF0000',
                                }}
                            />
                            <div
                                style={{
                                    width: 120,
                                    height: 120,
                                    borderRadius: '50%',
                                    backgroundColor: '#0000FF',
                                    boxShadow: '0 0 40px #0000FF',
                                }}
                            />
                        </div>
                    </AbsoluteFill>
                </Transition>
            </Sequence>

            {/* 场景 4: "There is no spoon" */}
            <Sequence
                from={fps * (introDuration + scene1Duration + scene2Duration)}
                durationInFrames={fps * scene3Duration}
            >
                <Transition type="fade">
                    <AbsoluteFill
                        style={{
                            backgroundColor: 'rgba(0, 0, 0, 0.8)',
                            justifyContent: 'center',
                            alignItems: 'center',
                        }}
                    >
                        <GlitchText text="THERE IS NO SPOON" color="#FFFFFF" />
                    </AbsoluteFill>
                </Transition>
            </Sequence>

            {/* 场景 5: 结尾 */}
            <Sequence
                from={fps * (introDuration + scene1Duration + scene2Duration + scene3Duration)}
                durationInFrames={fps * outroDuration}
            >
                <Transition type="zoom">
                    <AbsoluteFill
                        style={{
                            backgroundColor: 'rgba(0, 0, 0, 0.9)',
                            justifyContent: 'center',
                            alignItems: 'center',
                            flexDirection: 'column',
                            gap: 40,
                        }}
                    >
                        <GlitchText text="FREE YOUR MIND" />
                        <div
                            style={{
                                fontSize: 30,
                                color: '#00FF41',
                                fontFamily: 'monospace',
                                opacity: 0.7,
                            }}
                        >
                            Created with Remotion
                        </div>
                    </AbsoluteFill>
                </Transition>
            </Sequence>
        </AbsoluteFill>
    );
};
