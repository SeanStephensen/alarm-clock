import type { Skin } from './marks.tsx';
import type { Scene } from './model.ts';

export const INK = '#1E1F1D';
export const PAPER = '#F3F0E8';
export const NIGHT_SKY = '#2B3238';
export const FLOOR = '#C6C2B8';

export const LINE = 'SenLine';
export const LIGHT = 'SenLineLight';
export const BRUSH = 'SenBrush';

export const words = (scene: Scene) => (scene === 'day' ? INK : PAPER);

/** Ink or paper, whichever reads best on that stone in that scene. */
export const onStone = (scene: Scene, skin: Skin) => {
  const paper = scene === 'day' ? ['thunder', 'note'] : ['sunrise', 'thunder', 'note', 'sunset', 'plain'];
  return paper.includes(skin) ? PAPER : INK;
};
