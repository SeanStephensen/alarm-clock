import { DAYS, STOP_INFO, TYPE_INFO, TYPES, newId } from './model.ts';
import type { Cairn, Minutes, Scene, Stone, StoneType, VakState } from './model.ts';
import { sunTimes } from './sun.ts';

export const STEP = 5;
const DAY = 1440;
const NOON = 720;

export const clockTime = (m: Minutes) => {
  const t = ((Math.round(m) % DAY) + DAY) % DAY;
  const h = Math.floor(t / 60) % 12 || 12;
  return `${h}:${String(t % 60).padStart(2, '0')}`;
};

export const minutesOf = (d: Date): Minutes => d.getHours() * 60 + d.getMinutes();

export const dateKey = (d: Date) =>
  `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;

export const inOrder = (stones: Stone[]) => [...stones].sort((a, b) => a.at - b.at);

/** The moment a cairn is named for: its first waking sound, or its first stone. */
export function wakeAt(c: Cairn): Minutes {
  const o = inOrder(c.stones);
  return (o.find((x) => x.type === 'chime') ?? o.find((x) => x.type === 'thunder') ?? o[0])?.at ?? 0;
}

export interface Upcoming {
  cairn: Cairn;
  date: Date;
  inDays: number;
}

/** Every cairn once, soonest first. A cairn stays on today until its last stone is done. */
export function upcoming(cairns: Cairn[], now: Date): Upcoming[] {
  return cairns
    .filter((c) => c.stones.length > 0)
    .map((cairn) => {
      let inDays = (cairn.weekday - now.getDay() + 7) % 7;
      const last = Math.max(...cairn.stones.map((x) => x.at + (x.type === 'tide' ? 0 : x.lasts ?? 0)));
      if (inDays === 0 && last <= minutesOf(now)) inDays = 7;
      const date = new Date(now.getFullYear(), now.getMonth(), now.getDate() + inDays);
      return { cairn, date, inDays };
    })
    .sort((a, b) => a.inDays - b.inDays);
}

export const dayName = (u: Upcoming) =>
  u.inDays === 0 ? 'Today' : u.inDays === 1 ? 'Tomorrow' : DAYS[u.date.getDay()];

export const rests = (stone: Stone, date: Date) => stone.restsOn === dateKey(date);

/** The bed sensor is optional: with none, a tide stone does nothing and every other stone is untouched. */
export const hasBedSensor = (state: VakState) => state.groups.some((g) => g.bedSensor);

export const setBedSensor = (state: VakState, on: boolean): VakState => ({
  ...state,
  groups: state.groups.map((g, i) => (i ? g : { ...g, bedSensor: on ? { id: 'practice-bed', practice: true } : undefined })),
});

/** The stones to offer: a tide only makes sense with a sensor, and once in a cairn. */
export const offered = (state: VakState, c: Cairn): StoneType[] =>
  TYPES.filter((t) => t !== 'tide' || (hasBedSensor(state) && !c.stones.some((x) => x.type === 'tide')));

const room = (state: VakState, stone: Stone) =>
  (state.clocks.find((c) => c.id === stone.clockId)?.room ?? 'clock').toLowerCase();

/** The two short lines written on a stone. */
export function stoneLines(state: VakState, stone: Stone, resting = false): [string, string] {
  const t = clockTime(stone.at);
  if (resting) return [`Your ${stone.type}`, 'rests this once.'];
  switch (stone.type) {
    case 'sunrise':
      return ['Your sunrise', `starts at ${t}.`];
    case 'sunset':
      return ['Your sunset', `starts at ${t}.`];
    case 'chime':
      return ['You wake', `at ${t}.`];
    case 'thunder':
      return [`The ${room(state, stone)}`, `goes loud at ${t}.`];
    case 'tide':
      return hasBedSensor(state) ? ['Back in bed', `before ${t}?`] : ['This one needs', 'a bed sensor.'];
    case 'note':
      return [stone.words?.trim() || 'Your note', `at ${t}.`];
    case 'rain':
      return [['Rain falls', 'Waves roll in', 'Wind blows'][stone.choice ?? 0], `at ${t}.`];
  }
}

const COUNT = ['No', 'One', 'Two', 'Three', 'Four', 'Five'];
export function cairnFact(c: Cairn) {
  const n = c.stones.length;
  return n === 1 ? 'One stone in this cairn.' : `${COUNT[n] ?? n} stones in this cairn.`;
}

const change = (state: VakState, cairnId: string, f: (c: Cairn) => Cairn): VakState => ({
  ...state,
  cairns: state.cairns.map((c) => (c.id === cairnId ? f(c) : c)).filter((c) => c.stones.length > 0),
});

/** True when turning this stone carries the rest of the morning with it. */
export function leads(c: Cairn, stoneId: string) {
  const x = c.stones.find((q) => q.id === stoneId);
  return !!x && x.type === 'chime' && x.at === wakeAt(c) && x.at < NOON
    && c.stones.some((q) => q.id !== stoneId && q.at < NOON);
}

/**
 * Turn a stone by some minutes. The waking stone carries the other morning
 * stones, so the sunrise stays ahead of it and the kitchen stays behind it.
 * Nothing crosses midnight, and the morning stays in the morning.
 */
export function turn(state: VakState, cairnId: string, stoneId: string, by: Minutes): VakState {
  return change(state, cairnId, (c) => {
    const all = leads(c, stoneId);
    const moving = c.stones.filter((x) => x.id === stoneId || (all && x.at < NOON));
    const low = Math.min(...moving.map((x) => x.at));
    const high = Math.max(...moving.map((x) => x.at));
    const top = all ? NOON - STEP : DAY - STEP;
    const d = Math.max(-low, Math.min(top - high, by));
    const ids = new Set(moving.map((x) => x.id));
    return { ...c, stones: c.stones.map((x) => (ids.has(x.id) ? { ...x, at: x.at + d } : x)) };
  });
}

export const editStone = (state: VakState, cairnId: string, stoneId: string, with_: Partial<Stone>) =>
  change(state, cairnId, (c) => ({
    ...c,
    stones: c.stones.map((x) => (x.id === stoneId ? { ...x, ...with_ } : x)),
  }));

/** Lifting the last stone takes the cairn away with it. */
export const removeStone = (state: VakState, cairnId: string, stoneId: string) =>
  change(state, cairnId, (c) => ({ ...c, stones: c.stones.filter((x) => x.id !== stoneId) }));

export function addStone(state: VakState, cairnId: string, type: StoneType): [VakState, string] {
  const id = newId();
  const info = TYPE_INFO[type];
  const loud = type === 'thunder' ? state.clocks[1] : undefined;
  const c = state.cairns.find((x) => x.id === cairnId)!;
  const wake = c.stones.length ? wakeAt(c) : NOON;
  // A morning stone lands beside the wake-up that is already there.
  const near: Partial<Record<StoneType, number>> = { sunrise: -15, chime: 5, thunder: 15, note: 5 };
  const at = type === 'tide' && wake < NOON ? Math.min(NOON - STEP, wake + 150) : near[type] !== undefined && wake < NOON
    ? Math.max(0, Math.min(NOON - STEP, wake + near[type]!)) : info.at;
  const stone: Stone = {
    id, type, at, clockId: (loud ?? state.clocks[0]).id, choice: 0,
    ...(info.lasts ? { lasts: info.lasts[0] } : {}),
    ...(type === 'note' ? { words: '' } : {}),
  };
  return [change(state, cairnId, (x) => ({ ...x, stones: [...x.stones, stone] })), id];
}

export const freeDays = (state: VakState) =>
  [1, 2, 3, 4, 5, 6, 0].filter((d) => !state.cairns.some((c) => c.weekday === d));

export function addCairn(state: VakState, weekday: number): [VakState, string] {
  const id = newId();
  const stone: Stone = { id: newId(), type: 'chime', at: 420, clockId: state.clocks[0].id, choice: 0 };
  return [{ ...state, cairns: [...state.cairns, { id, groupId: state.groups[0].id, weekday, stones: [stone] }] }, id];
}

// --- The room: what the clocks do at any minute -------------------------------

export interface Span { from: Minutes; to: Minutes; name: 'Morning' | 'Evening' }

/** The stretches of a day worth playing through. */
export function spans(c: Cairn): Span[] {
  const cut = (list: Stone[], name: Span['name']): Span[] => {
    if (!list.length) return [];
    const from = Math.min(...list.map((x) => x.at)) - 15;
    const to = Math.max(...list.map((x) => (x.type === 'tide' ? x.at - 15 : x.at + (x.lasts ?? 0)))) + 15;
    return [{ from: Math.max(0, from), to: Math.min(DAY - 1, to), name }];
  };
  return [
    ...cut(c.stones.filter((x) => x.at < NOON), 'Morning'),
    ...cut(c.stones.filter((x) => x.at >= NOON), 'Evening'),
  ];
}

export interface Moment {
  /** 0 is dark, 1 is the light at full. */
  light: number;
  white: boolean;
  says: string;
  screen?: string;
  loud: boolean;
  /** The stone ringing at this minute, until it is stopped. */
  ringing?: Stone;
  /** The bed sensor is being listened to. */
  watching: boolean;
}

/** How long the room lets a stone ring before the day moves on. */
const RING = 5;

/** Stopping quiets everything ringing on that one clock. Every other clock stays as it was. */
export const stopClock = (c: Cairn, ringing: Stone, t: Minutes, stopped: string[]) => [
  ...stopped,
  ...c.stones.filter((x) => x.id === ringing.id
    || (x.clockId === ringing.clockId && (x.type === 'chime' || x.type === 'thunder') && x.at <= t && t < x.at + RING)).map((x) => x.id),
];

/** From this minute on, a tide stone watches the bed: once the last waking stone has had its say. */
const watchFrom = (stones: Stone[]) =>
  Math.max(...stones.filter((x) => x.at < NOON && (x.type === 'chime' || x.type === 'thunder')).map((x) => x.at + 5), 0);

/** When a tide stone wakes you again, if you lie down at `down` and stay there. */
export function tideWakesAt(stones: Stone[], down: Minutes): Minutes | undefined {
  const tide = stones.find((x) => x.type === 'tide');
  if (!tide) return undefined;
  const at = Math.max(down, watchFrom(stones)) + (tide.lasts ?? 5);
  return at <= tide.at ? at : undefined;
}

export function momentAt(state: VakState, c: Cairn, date: Date, span: Span, t: Minutes, inBedFrom?: Minutes, stopped: string[] = []): Moment {
  const live = inOrder(c.stones).filter((x) => !rests(x, date) && x.at >= span.from && x.at <= span.to);
  let light = 0;
  let white = false;
  let screen: string | undefined;
  let loud = false;
  let ringing: Stone | undefined;
  const quiet = (x: Stone) => `${STOP_INFO[x.stop ?? 'move'].did} It is quiet.`;
  let says = span.name === 'Morning' ? 'Everything is quiet.' : 'The evening is yours.';
  // Before a sunset begins, its light is already on.
  const down = live.find((x) => x.type === 'sunset');
  if (down && t < down.at) {
    light = 1;
    white = down.choice === 1;
  }
  for (const x of live) {
    if (x.type === 'tide') continue;
    if (t < x.at) break;
    const part = Math.min(1, (t - x.at) / (x.lasts || 1));
    switch (x.type) {
      case 'sunrise':
        light = part;
        white = x.choice === 1;
        says = part >= 1 ? 'Your sunrise is all the way up.' : part >= 0.75 ? 'Your sunrise is nearly up.'
          : part >= 0.35 ? 'Your sunrise is half way up.' : 'Your sunrise is beginning.';
        break;
      case 'sunset':
        light = 1 - part;
        white = x.choice === 1;
        says = part >= 1 ? 'The light is out.' : 'The light is going down.';
        break;
      case 'chime':
        says = ['A bell wakes you.', 'Birds wake you.', 'A piano wakes you.'][x.choice ?? 0];
        if (stopped.includes(x.id)) says = quiet(x);
        else if (t < x.at + RING) ringing = x;
        break;
      case 'thunder':
        says = `The ${room(state, x)} is loud now.`;
        if (stopped.includes(x.id)) says = quiet(x);
        else if (t < x.at + RING) {
          ringing = x;
          loud = true;
        }
        break;
      case 'note':
        screen = x.words?.trim() || undefined;
        says = 'Your note is on the screen.';
        break;
      case 'rain':
        says = part >= 1 ? 'The sound has faded away.' : ['Rain is falling.', 'Waves are rolling in.', 'Wind is blowing.'][x.choice ?? 0];
        break;
    }
  }
  const tide = hasBedSensor(state) ? live.find((x) => x.type === 'tide') : undefined;
  const watching = !!tide && t >= watchFrom(live) && t <= tide.at;
  if (tide && inBedFrom !== undefined && t >= inBedFrom) {
    const again = tideWakesAt(live, inBedFrom);
    if (again === undefined || t < again) says = 'You are back in bed.';
    else if (stopped.includes(tide.id)) says = quiet(tide);
    else {
      says = tide.choice === 1 ? 'Up again. It is loud now.' : 'Up again. The bell rings.';
      if (t < again + RING) ringing = tide;
      loud = tide.choice === 1 && t < again + RING;
    }
  } else if (watching && t >= watchFrom(live) + 5) says = 'The tide stone is watching.';
  return { light, white, says, screen, loud, ringing, watching };
}

// --- Which of the two scenes to show ------------------------------------------

export function sceneAt(state: VakState, now: Date): { scene: Scene; night: boolean } {
  const { view, handScene, place } = state.settings;
  if (view === 'hand') return { scene: handScene, night: false };
  const t = minutesOf(now);
  const today = state.cairns.find((c) => c.weekday === now.getDay());
  const morning = today ? inOrder(today.stones).filter((x) => x.at < NOON) : [];
  let up = morning.length ? wakeAt({ ...today!, stones: morning }) : 420;
  let down = today?.stones.find((x) => x.type === 'sunset')?.at
    ?? today?.stones.find((x) => x.type === 'rain')?.at ?? 1290;
  if (view === 'sun' && place) {
    const sun = sunTimes(now, place.lat, place.lon);
    if (sun === 'up') return { scene: 'day', night: false };
    if (sun === 'down') return { scene: 'evening', night: false };
    up = sun.rise;
    down = sun.set;
  }
  const scene = up <= down ? (t >= up && t < down ? 'day' : 'evening') : (t >= up || t < down ? 'day' : 'evening');
  return { scene, night: scene === 'evening' && (t >= 1380 || t < 240) };
}
