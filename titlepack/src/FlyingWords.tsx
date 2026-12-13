// FLYING WORDS (fly-past slam): a word starts huge and blurred near the lens, flies past her head,
// and slams flat on the wall behind her. Render with alpha and place UNDER her cut-out layer.
import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, Easing} from 'remotion';
import {colors, serif, Accent} from './theme';

export type FlyingWordsProps = {
  words: {text: string; startFrame: number; side: 'left' | 'right'; accent: Accent}[];
  flightFrames: number;     // 8-12: lens to wall
  wallY: number;            // % from top where the word lands (behind her head = 22-30)
};

export const FlyingWords: React.FC<FlyingWordsProps> = ({words, flightFrames, wallY}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      {words.map((w, i) => {
        const t = frame - w.startFrame;
        if (t < 0) return null;
        const p = interpolate(t, [0, flightFrames], [0, 1], {extrapolateRight: 'clamp', easing: Easing.in(Easing.quad)});
        const dir = w.side === 'left' ? -1 : 1;
        const x = interpolate(p, [0, 0.6, 1], [dir * 520, dir * 260, 0]);
        const y = interpolate(p, [0, 1], [55, wallY]);
        const scale = interpolate(p, [0, 1], [5, 1]);
        const blur = interpolate(p, [0, 0.8, 1], [30, 6, 0]);
        const landed = t >= flightFrames;
        const squash = landed ? interpolate(t - flightFrames, [0, 3, 6], [1.12, 0.96, 1], {extrapolateRight: 'clamp'}) : 1;
        return (
          <div key={i} style={{position: 'absolute', left: '50%', top: `${y}%`, transform: `translate(-50%,-50%) translateX(${x}px) scale(${scale * squash})`,
            filter: `blur(${blur}px)`, fontFamily: serif, fontWeight: 800, fontSize: 260, color: colors[w.accent], letterSpacing: -4,
            textShadow: '0 10px 40px rgba(0,0,0,.4)'}}>{w.text}</div>
        );
      })}
    </AbsoluteFill>
  );
};

export const flyingWordsSfx = (p: FlyingWordsProps) => p.words.flatMap((w) => [
  {frame: w.startFrame, sfx: 'whoosh-by'}, {frame: w.startFrame + p.flightFrames, sfx: 'impact-boom'}]);
