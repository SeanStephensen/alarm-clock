import { G, Path } from 'react-native-svg';

import type { StoneType } from './model.ts';

export type Skin = StoneType | 'plain';

// Each stone type has a small sign as well as a colour, so nobody has to tell
// two stones apart by colour alone. Drawn around 0,0 in a 20 unit square.
const SIGN: Record<StoneType, string> = {
  sunrise: 'M-9 5H9M-5.5 5A5.5 5.5 0 0 1 5.5 5M0 -8V-4.5M-8 -4L-5.6 -1.8M8 -4L5.6 -1.8',
  chime: 'M-7.5 4.5H7.5C5.6 2.8 5.4 .8 5.4 -2A5.4 5.4 0 0 0 -5.4 -2C-5.4 .8 -5.6 2.8 -7.5 4.5ZM-1.8 8.2H1.8',
  thunder: 'M2.6 -9L-5.4 1.2H-.4L-2.6 9L5.4 -1.2H.4Z',
  note: 'M-8 -5.5H8M-8 0H8M-8 5.5H1',
  rain: 'M-5 -7.5L-7.6 1M1.6 -4L-1 4.5M7.6 -7.5L5 1M-5.6 5L-6.5 8M6 5L5.1 8',
  tide: 'M-9 -6.5V7M-9 3.5H9M9 7V1.8A3.2 3.2 0 0 0 5.8 -1.4H-1.5V3.5M-5.3 -1.2V-1.1',
  sunset: 'M-9 -4H9M-5.5 -4A5.5 5.5 0 0 0 5.5 -4M0 5V9M-2.4 6.8L0 9.2L2.4 6.8',
};

export function Sign({ type, color, matrix, size = 1 }: { type: StoneType; color: string; matrix: number[]; size?: number }) {
  return (
    <G transform={`matrix(${matrix.join(' ')})`}>
      <G transform={`scale(${size})`}>
        <Path d={SIGN[type]} fill="none" stroke={color} strokeWidth={1.7} strokeLinecap="round" strokeLinejoin="round" />
      </G>
    </G>
  );
}

/** A filled hexagon: this is the one you picked. */
export const Chosen = ({ color, matrix, size }: { color: string; matrix: number[]; size: number }) => (
  <G transform={`matrix(${matrix.join(' ')})`}>
    <Path d="M0 -9L7.8 -4.5V4.5L0 9L-7.8 4.5V-4.5Z" transform={`scale(${size})`} fill={color} />
  </G>
);

/** Where a side of a stone lands on the screen, so words can lie flat on it. */
export function sideMatrix(angle: number, apothem: number, unit: number, elevation: number, cx: number, cy: number) {
  const a = (angle * Math.PI) / 180;
  const e = (elevation * Math.PI) / 180;
  return [
    -Math.sin(a),
    -Math.cos(a) * Math.sin(e),
    0,
    Math.cos(e),
    cx + Math.cos(a) * apothem * unit,
    cy - Math.sin(a) * apothem * unit * Math.sin(e),
  ].map((v) => Math.round(v * 1000) / 1000);
}
