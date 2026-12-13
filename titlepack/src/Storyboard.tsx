// STORYBOARD: free example video for each Notion post. A stand-in figure acts out every beat while the real
// title-pack styles play, with VOICE and BODY cues so Jani sees exactly when to go high, low, jump, snap or swipe.
import React from 'react';
import {AbsoluteFill, Sequence, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {colors, serif, condensed} from './theme';
import {WordSlam} from './WordSlam';
import {FlyingWords} from './FlyingWords';
import {LightbulbPop} from './LightbulbPop';

type Beat = [number, number, string, string, string, string | null, string];
export type StoryboardProps = {key_: string; title: string; date: string; signature: string; beats: Beat[]};

const VOICE: Record<string, {h: number; c: string; label: string}> = {
  PAUSE: {h: 0.05, c: '#8a7f86', label: 'SILENCE'}, WHISPER: {h: 0.25, c: colors.teal, label: 'WHISPER'},
  LOW: {h: 0.4, c: colors.teal, label: 'LOW + SLOW'}, NORMAL: {h: 0.6, c: colors.cream, label: 'NORMAL'},
  HIGH: {h: 0.95, c: colors.gold, label: 'GO HIGH / BIG'}, BREAK: {h: 0.3, c: colors.blush, label: 'LET IT SOFTEN'},
};

const Figure: React.FC<{body: string; t: number; fps: number}> = ({body, t, fps}) => {
  const b = body.toUpperCase();
  const jump = b.includes('JUMP') ? -Math.max(0, Math.sin(Math.min(1, t / (fps * 0.6)) * Math.PI)) * 220 : 0;
  const lean = b.includes('LEAN') ? interpolate(t, [0, 10], [1, 1.12], {extrapolateRight: 'clamp'}) : 1;
  const walk = b.includes('WALK') ? interpolate(t, [0, fps * 1.5], [1, 1.5], {extrapolateRight: 'clamp'}) : 1;
  const stand = b.includes('STAND') ? interpolate(t, [0, 10], [60, 0], {extrapolateRight: 'clamp'}) : 0;
  const armUp = b.includes('POINT') || b.includes('SNAP') || b.includes('SWIPE') || b.includes('FINGER');
  const swipe = b.includes('SWIPE') ? interpolate(t, [0, 12], [-200, 200], {extrapolateRight: 'clamp'}) : 0;
  const snapFlash = b.includes('SNAP') && t > 8 && t < 16;
  return (
    <div style={{position: 'absolute', left: '50%', bottom: 430, transform: `translateX(-50%) translateY(${jump + stand}px) scale(${lean * walk})`, transformOrigin: 'bottom center'}}>
      <svg width="420" height="720" viewBox="0 0 420 720">
        <circle cx="210" cy="140" r="95" fill={colors.plum} />
        <path d="M60 720 C60 420 120 300 210 300 C300 300 360 420 360 720 Z" fill={colors.plum} />
        {armUp && <g transform={`translate(${swipe},0)`}><path d="M300 380 L390 220" stroke={colors.plum} strokeWidth="44" strokeLinecap="round" />
          {snapFlash && <circle cx="392" cy="210" r="42" fill={colors.gold} opacity="0.9" />}</g>}
      </svg>
    </div>
  );
};

const Fx: React.FC<{fx: string; durationFrames: number}> = ({fx, durationFrames}) => {
  const [kind, rest = ''] = fx.split(/:(.*)/s);
  if (kind === 'slam') { const [w, a] = rest.split('|'); const words = w.split(' ');
    return <WordSlam words={words} framesPerWord={Math.max(4, Math.min(8, Math.floor(durationFrames / (words.length + 2))))} accentIndex={Number(a)} accent="blush" yPercent={34} holdFrames={durationFrames} />; }
  if (kind === 'fly') return <FlyingWords words={[{text: rest, startFrame: 0, side: 'right', accent: 'cream'}]} flightFrames={10} wallY={24} />;
  if (kind === 'bulb') return <LightbulbPop snapFrame={8} xPercent={50} yPercent={22} caption={rest} holdFrames={durationFrames} />;
  if (kind === 'wall') return <AbsoluteFill><div style={{position: 'absolute', top: 300, width: '100%', textAlign: 'center', fontFamily: condensed, fontSize: 300, lineHeight: 0.9, color: colors.cream, opacity: 0.9}}>{rest}<br/>{rest}<br/>{rest}</div></AbsoluteFill>;
  if (kind === 'cta') return <AbsoluteFill><div style={{position: 'absolute', bottom: 520, left: '50%', transform: 'translateX(-50%)', background: colors.cream, color: colors.plum, borderRadius: 28, padding: '22px 40px', fontFamily: condensed, fontSize: 72, whiteSpace: 'nowrap'}}>{rest}</div></AbsoluteFill>;
  if (kind === 'reveal') return <AbsoluteFill style={{background: '#EFE6DA'}} />;
  if (kind === 'spot') return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 55%, rgba(201,162,74,.35), rgba(26,18,32,.85) 55%)'}} />;
  return null;
};

export const Storyboard: React.FC<StoryboardProps> = ({key_, title, date, signature, beats}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const sec = frame / fps;
  const idx = Math.max(0, beats.findIndex((b) => sec >= b[0] && sec < b[0] + b[1]));
  const beat = beats[idx] ?? beats[beats.length - 1];
  const v = VOICE[beat[3]] ?? VOICE.NORMAL;
  const t = frame - Math.round(beat[0] * fps);
  const wobble = beat[3] === 'PAUSE' ? 0 : Math.abs(Math.sin(frame / 3)) * 0.15;
  const won = beats.some((b) => b[5]?.startsWith('spot')) && sec > (beats.find((b) => b[4].includes('JUMP'))?.[0] ?? 999);
  return (
    <AbsoluteFill style={{background: won ? 'linear-gradient(#5a3a2a,#C9A24A)' : 'linear-gradient(#3a2734,#7a5a52)', fontFamily: serif}}>
      <Figure body={beat[4]} t={t} fps={fps} />
      {beats.map((b, i) => b[5] ? (
        <Sequence key={i} from={Math.round(b[0] * fps)} durationInFrames={Math.round(b[1] * fps)}><Fx fx={b[5]} durationFrames={Math.round(b[1] * fps)} /></Sequence>) : null)}
      {/* Top: post + timecode */}
      <div style={{position: 'absolute', top: 60, left: 60, right: 60, color: colors.cream}}>
        <div style={{fontFamily: condensed, fontSize: 40, letterSpacing: 2, color: colors.gold}}>EXAMPLE · {date} · {key_}</div>
        <div style={{fontSize: 46, fontWeight: 800, lineHeight: 1.1}}>{title}</div>
        <div style={{fontSize: 30, opacity: 0.8, marginTop: 6}}>{signature}</div>
      </div>
      {/* Bottom panel: what to say, how, what to do */}
      <div style={{position: 'absolute', bottom: 0, left: 0, right: 0, height: 420, background: 'rgba(26,18,32,.92)', padding: '28px 50px', color: colors.cream}}>
        <div style={{display: 'flex', gap: 18, alignItems: 'center'}}>
          <div style={{fontFamily: condensed, fontSize: 34, background: v.c, color: colors.ink, padding: '6px 16px', borderRadius: 10}}>VOICE: {v.label}</div>
          <div style={{flex: 1, height: 26, background: '#3a2c40', borderRadius: 13, overflow: 'hidden'}}>
            <div style={{width: `${Math.min(100, (v.h + wobble) * 100)}%`, height: '100%', background: v.c}} /></div>
          <div style={{fontFamily: condensed, fontSize: 34}}>{sec.toFixed(1)}s</div>
        </div>
        <div style={{fontSize: 48, fontWeight: 800, lineHeight: 1.15, marginTop: 18}}>“{beat[2]}”</div>
        <div style={{fontSize: 32, marginTop: 14, color: colors.blush}}>DO: {beat[4]}</div>
        <div style={{fontSize: 28, marginTop: 8, opacity: 0.75}}>SOUND: {beat[6]}</div>
        <div style={{position: 'absolute', bottom: 0, left: 0, height: 10, width: `${(frame / durationInFrames) * 100}%`, background: colors.gold}} />
      </div>
    </AbsoluteFill>
  );
};
