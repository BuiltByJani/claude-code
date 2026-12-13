// LIGHTBULB POP: on her finger snap, a warm bulb pops in above her head, glows, and a short line types under it.
import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {colors, serif} from './theme';

export type LightbulbPopProps = {
  snapFrame: number;        // frame of her snap in the footage
  xPercent: number;         // above her head
  yPercent: number;
  caption: string;          // e.g. "what can I control today?"
  holdFrames: number;
};

export const LightbulbPop: React.FC<LightbulbPopProps> = ({snapFrame, xPercent, yPercent, caption, holdFrames}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame - snapFrame;
  if (t < 0) return null;
  const pop = spring({frame: t, fps, config: {damping: 9, stiffness: 260}});
  const glow = interpolate(t, [2, 8, 14], [0, 1, 0.75], {extrapolateRight: 'clamp'});
  const typed = Math.floor(interpolate(t, [8, 8 + caption.length * 1.5], [0, caption.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const out = interpolate(t, [holdFrames, holdFrames + 6], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: out}}>
      <div style={{position: 'absolute', left: `${xPercent}%`, top: `${yPercent}%`, transform: `translate(-50%,-50%) scale(${pop})`, textAlign: 'center'}}>
        <svg width="220" height="300" viewBox="0 0 220 300">
          <defs><radialGradient id="g"><stop offset="0%" stopColor="#FFF6D8"/><stop offset="70%" stopColor={colors.gold}/><stop offset="100%" stopColor={colors.gold} stopOpacity="0"/></radialGradient></defs>
          <circle cx="110" cy="105" r={150 * glow} fill="url(#g)" opacity={0.45 * glow}/>
          <path d="M110 20c-48 0-82 36-82 80 0 30 16 50 32 66 10 10 14 20 14 32h72c0-12 4-22 14-32 16-16 32-36 32-66 0-44-34-80-82-80z" fill="#FFF6D8" stroke={colors.cream} strokeWidth="6"/>
          <rect x="76" y="206" width="68" height="18" rx="6" fill={colors.cream}/><rect x="80" y="230" width="60" height="18" rx="6" fill={colors.cream}/>
        </svg>
        <div style={{fontFamily: serif, fontWeight: 800, fontSize: 64, color: colors.cream, maxWidth: 820, textShadow: '0 6px 24px rgba(0,0,0,.45)'}}>{caption.slice(0, typed)}</div>
      </div>
    </AbsoluteFill>
  );
};

export const lightbulbSfx = (p: LightbulbPopProps) => [{frame: p.snapFrame, sfx: 'snap'}, {frame: p.snapFrame + 2, sfx: 'ding'}];
