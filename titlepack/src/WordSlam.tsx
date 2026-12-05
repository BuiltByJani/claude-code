// WORD SLAM: words slam in one by one from the camera (300% -> 100%), 3-frame shake on each hit.
// Exported with alpha (ProRes 4444) so it sits behind or in front of Jani's cut-out.
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {colors, condensed, SAFE, Accent} from './theme';

export type WordSlamProps = {
  words: string[];          // e.g. ["I", "WANT", "YOU", "TO", "WATCH."]
  framesPerWord: number;    // 6-10 looks right at 30 fps
  accentIndex: number;      // which word gets the accent colour (-1 = none)
  accent: Accent;           // blush | gold | teal (never red/orange)
  yPercent: number;         // vertical centre, 30-60 keeps it inside the safe zone
  holdFrames: number;       // hold after the last word before the exit
};

export const WordSlam: React.FC<WordSlamProps> = ({words, framesPerWord, accentIndex, accent, yPercent, holdFrames}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const lastIn = (words.length - 1) * framesPerWord;
  const exitStart = lastIn + framesPerWord + holdFrames;
  const exit = interpolate(frame, [exitStart, exitStart + 5], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const currentHit = Math.floor(frame / framesPerWord);
  const sinceHit = frame - currentHit * framesPerWord;
  const shake = currentHit < words.length && sinceHit < 3 ? (sinceHit % 2 === 0 ? 8 : -8) : 0;

  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: exit, transform: `translate(${shake}px, ${-shake / 2}px)`}}>
      <div style={{position: 'absolute', top: `${yPercent}%`, left: SAFE.side, right: SAFE.side, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 24, transform: 'translateY(-50%)'}}>
        {words.map((w, i) => {
          const start = i * framesPerWord;
          const s = spring({frame: frame - start, fps, config: {damping: 14, stiffness: 220, mass: 0.6}});
          const scale = interpolate(s, [0, 1], [3, 1], {easing: Easing.out(Easing.cubic)});
          const blur = interpolate(frame - start, [0, 4], [18, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          if (frame < start) return null;
          return (
            <span key={i} style={{fontFamily: condensed, fontSize: 170, lineHeight: 1, textTransform: 'uppercase',
              color: i === accentIndex ? colors[accent] : colors.cream, transform: `scale(${scale})`, filter: `blur(${blur}px)`,
              textShadow: '0 8px 30px rgba(0,0,0,.35)'}}>{w}</span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

export const wordSlamSfx = (p: WordSlamProps) => p.words.map((_, i) => ({frame: i * p.framesPerWord, sfx: i === p.words.length - 1 ? 'impact-boom' : 'whoosh'}));
