import React from 'react';
import {Composition} from 'remotion';
import {WordSlam} from './WordSlam';
import {FlyingWords} from './FlyingWords';
import {LightbulbPop} from './LightbulbPop';
import {FPS, W, H} from './theme';
import {Storyboard, StoryboardProps} from './Storyboard';

export const Root: React.FC = () => (
  <>
    <Composition id="WordSlam" component={WordSlam} fps={FPS} width={W} height={H} durationInFrames={90}
      defaultProps={{words: ['I', 'WANT', 'YOU', 'TO', 'WATCH.'], framesPerWord: 7, accentIndex: 4, accent: 'blush' as const, yPercent: 42, holdFrames: 20}} />
    <Composition id="FlyingWords" component={FlyingWords} fps={FPS} width={W} height={H} durationInFrames={90}
      defaultProps={{words: [{text: '2027', startFrame: 0, side: 'right' as const, accent: 'cream' as const}], flightFrames: 10, wallY: 26}} />
    <Composition id="LightbulbPop" component={LightbulbPop} fps={FPS} width={W} height={H} durationInFrames={90}
      defaultProps={{snapFrame: 0, xPercent: 50, yPercent: 24, caption: 'what can I control today?', holdFrames: 70}} />
    <Composition id="Storyboard" component={Storyboard} fps={FPS} width={W} height={H} durationInFrames={300}
      defaultProps={{key_: 'A', title: 'Example', date: '', signature: '', beats: [[0, 3, 'Line', 'NORMAL', 'JUMP', null, 'whoosh']]} as StoryboardProps}
      calculateMetadata={({props}) => { const last = props.beats[props.beats.length - 1]; return {durationInFrames: Math.ceil((last[0] + last[1] + 0.5) * FPS)}; }} />
  </>
);
