import { Composition, registerRoot } from 'remotion';
import { MatrixMontage } from './compositions/MatrixMontage';
import { MatrixHighlight } from './compositions/MatrixHighlight';

export const RemotionRoot = () => {
    return (
        <>
            <Composition
                id="MatrixMontage"
                component={MatrixMontage}
                durationInFrames={540}
                fps={30}
                width={1920}
                height={1080}
            />
            <Composition
                id="MatrixHighlight"
                component={MatrixHighlight}
                durationInFrames={750}
                fps={30}
                width={1920}
                height={1080}
            />
        </>
    );
};

registerRoot(RemotionRoot);
