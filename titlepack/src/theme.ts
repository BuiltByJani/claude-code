// Jani's text look. Any colour (Nov 28: "I love girl colors... red pops"); girly palettes lead.
// Fonts ship inside the project (npm @fontsource, OFL licence, commercial use OK), so renders work offline
// and look identical on every machine.
import '@fontsource/playfair-display/800.css';
import '@fontsource/anton/400.css';

export const serif = "'Playfair Display', serif";
export const condensed = "'Anton', sans-serif";

export const colors = {
  cream: '#F6F0E8',
  blush: '#E8A9B8',
  gold: '#C9A24A',
  plum: '#4A1F3D',
  teal: '#5FA8A0',
  ink: '#1A1220',
  // Girly + pop accents (Nov 28)
  barbiePink: '#FF3EA5',
  bubblegum: '#FF8AC8',
  lavender: '#B9A3FF',
  babyBlue: '#A9D6FF',
  cherry: '#E0245E',
  petal: '#FFB7C9',
  strawberry: '#FF6F91',
  hotPink: '#FF5FA8',
  orchid: '#A66BFF',
  lilac: '#E7D7FF',
  red: '#E5383B',
  electricBlue: '#2F80ED',
  emerald: '#27AE60',
  white: '#FFFFFF',
};
export type Accent = keyof typeof colors;

// Safe zone for 1080x1920: keep top 250 px and bottom 420 px clear.
export const SAFE = {top: 250, bottom: 420, side: 80};
export const FPS = 30;
export const W = 1080;
export const H = 1920;

// Sound cue sheet each style expects the editor to drop on the timeline (frame offsets).
export type SfxCue = {frame: number; sfx: 'whoosh' | 'whoosh-by' | 'impact-boom' | 'snap' | 'ding' | 'pop'};
