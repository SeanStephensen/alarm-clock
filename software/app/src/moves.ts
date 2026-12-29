// How moving a clock stops it. The app uses the words; the clock's firmware
// follows the same rule, so it is written and tested here once.
// When it is not sure, a clock keeps ringing.

import type { Stop } from './model.ts';

export type Rest = 'upright' | 'leaning';

/** One reading of the tip sensor: seconds since the sound began, and degrees leaned back. */
export interface Reading {
  s: number;
  tilt: number;
  /** Rolled onto its left or right side. */
  onSide?: boolean;
}

// All four are first guesses, to be measured on the breadboard.
/** How far a surface may slope, or a hand may miss, and still count as a rest. */
export const NEAR = 15;
/** Resting means no more than this much movement... */
export const STILL = 3;
/** ...for this many seconds. */
export const SETTLE = 1;
/** A smaller swing than this is a bump, not a rock. */
export const ROCK = 8;

/** Which rest this is, if it is one. On its face, back or side is not. */
export function restAt({ tilt, onSide }: Reading): Rest | undefined {
  if (onSide) return undefined;
  if (Math.abs(tilt) <= NEAR) return 'upright';
  return Math.abs(tilt - 45) <= NEAR ? 'leaning' : undefined;
}

/**
 * The second at which the sound stops, or undefined if it keeps ringing.
 * The clock compares with the first rest it is settled in once the sound has
 * begun, never with a fixed position, so it works from either one. Call it
 * afresh for each ring: what happened in a snooze is not in the readings.
 */
export function stopsAt(readings: Reading[], stop: Stop = 'move'): number | undefined {
  if (stop === 'touch') return undefined;
  let began: Rest | undefined;
  let restTilt = 0;
  let swing = 0;
  let from = 0;
  for (let i = 0; i < readings.length; i++) {
    const now = readings[i];
    // Start the wait again whenever it has moved since the wait began.
    if (readings.slice(from, i).some((r) => Math.abs(r.tilt - now.tilt) > STILL || !!r.onSide !== !!now.onSide)) from = i;
    if (began) swing = Math.max(swing, now.onSide ? 90 : Math.abs(now.tilt - restTilt));
    const rest = restAt(now);
    if (!rest || now.s - readings[from].s < SETTLE) continue;
    if (!began) began = rest;
    else if (stop === 'move' ? rest !== began : rest === 'leaning' && swing >= ROCK) return now.s;
    restTilt = now.tilt;
    swing = 0;
  }
  return undefined;
}
