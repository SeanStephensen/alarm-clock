// The words the app uses: a cairn is one alarm, a stone is one sentence in it.
// Nothing here touches the screen or the phone, so it can be tested on its own.

export type StoneType = 'sunrise' | 'chime' | 'thunder' | 'note' | 'rain' | 'sunset' | 'tide';
export type Scene = 'day' | 'evening';
export type ViewRule = 'sun' | 'clocks' | 'hand';

/** What quiets a ringing clock. 'move' is any change of position, from either rest to the other. */
export type Stop = 'move' | 'touch' | 'rock';

/** Minutes after midnight, 0 to 1439. */
export type Minutes = number;

export interface Clock {
  id: string;
  room: string;
}

/**
 * The clocks one person's app is paired with. A clock carries no owner, and
 * its id may sit in more than one group, so a shared clock needs no new shape.
 */
export interface Group {
  id: string;
  clockIds: string[];
  /** Optional. Feels weight on one side of a bed, not sleep. Everything else works without it. */
  bedSensor?: { id: string; practice: boolean };
}

export interface Stone {
  id: string;
  type: StoneType;
  at: Minutes;
  clockId: string;
  /** How long the light or the sound takes, in minutes. For a tide, how long in bed is too long. */
  lasts?: number;
  /** Which light or sound, as an index into the choices for its type. */
  choice?: number;
  /** For a stone that rings. Missing means 'move'. */
  stop?: Stop;
  /** Words on the clock's screen, for a note. */
  words?: string;
  /** A date (YYYY-MM-DD) on which this stone stays quiet. */
  restsOn?: string;
}

export interface Cairn {
  id: string;
  groupId: string;
  /** 0 is Sunday, as in Date. */
  weekday: number;
  stones: Stone[];
}

export interface Settings {
  view: ViewRule;
  handScene: Scene;
  place?: { lat: number; lon: number };
}

export interface VakState {
  version: 1;
  clocks: Clock[];
  groups: Group[];
  cairns: Cairn[];
  settings: Settings;
}

export const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
export const MAX_STONES = 5;

export const TYPES: StoneType[] = ['sunrise', 'chime', 'thunder', 'note', 'rain', 'sunset', 'tide'];

export const TYPE_INFO: Record<
  StoneType,
  { name: string; does: [string, string]; at: Minutes; choices: string[]; lasts?: number[] }
> = {
  sunrise: {
    name: 'Sunrise',
    does: ['The light', 'climbs.'],
    at: 6 * 60 + 15,
    choices: ['The light is warm.', 'The light is white.'],
    lasts: [15, 30, 45],
  },
  chime: {
    name: 'Chime',
    does: ['A soft sound', 'wakes you.'],
    at: 6 * 60 + 30,
    choices: ['A bell rings softly.', 'Birds sing softly.', 'A piano plays softly.'],
  },
  thunder: {
    name: 'Thunder',
    does: ['A loud sound', 'gets you up.'],
    at: 6 * 60 + 45,
    choices: ['It is loud.', 'It is very loud.'],
  },
  note: {
    name: 'Note',
    does: ['Your words', 'on the screen.'],
    at: 6 * 60 + 40,
    choices: [],
  },
  rain: {
    name: 'Rain',
    does: ['A sound', 'to sleep to.'],
    at: 22 * 60,
    choices: ['Rain falls.', 'Waves roll in.', 'Wind blows.'],
    lasts: [30, 45, 60],
  },
  sunset: {
    name: 'Sunset',
    does: ['The light', 'goes down.'],
    at: 21 * 60 + 30,
    choices: ['The light is warm.', 'The light is white.'],
    lasts: [30, 45, 60],
  },
  // Its time is when it stops watching. It starts once the last alarm is over.
  tide: {
    name: 'Tide',
    does: ['Back in bed?', 'Up again.'],
    at: 9 * 60,
    choices: ['Then a bell rings softly.', 'Then it is loud.'],
    lasts: [5, 10, 15, 2],
  },
};

export const RINGS: StoneType[] = ['chime', 'thunder', 'tide'];
export const STOPS: Stop[] = ['move', 'touch', 'rock'];
/** The sentence on a stone, the thing to do in the room, and what you then did. */
export const STOP_INFO: Record<Stop, { rule: string; act: string; did: string }> = {
  move: { rule: 'Change its position to stop it.', act: 'Change its position', did: 'You moved it.' },
  touch: { rule: 'Touch the top to stop it.', act: 'Touch the top', did: 'You touched it.' },
  rock: { rule: 'Rock it to stop it.', act: 'Rock it', did: 'You rocked it.' },
};

let made = 0;
export const newId = () => `${Date.now().toString(36)}-${(made++).toString(36)}`;

const s = (id: string, type: StoneType, at: Minutes, clockId: string, more: Partial<Stone> = {}): Stone => ({
  id,
  type,
  at,
  clockId,
  choice: 0,
  ...(TYPE_INFO[type].lasts ? { lasts: TYPE_INFO[type].lasts![0] } : {}),
  ...more,
});

/** Practice data, so the app has something to show before a clock exists. */
export function firstState(): VakState {
  const b = 'bedroom';
  const k = 'kitchen';
  const day = (weekday: number, stones: Stone[]): Cairn => ({ id: `day-${weekday}`, groupId: 'mine', weekday, stones });
  return {
    version: 1,
    clocks: [
      { id: b, room: 'Bedroom' },
      { id: k, room: 'Kitchen' },
    ],
    groups: [{ id: 'mine', clockIds: [b, k] }],
    cairns: [
      day(1, [s('m1', 'sunrise', 375, b), s('m2', 'chime', 390, b), s('m3', 'thunder', 405, k)]),
      day(2, [s('t1', 'sunrise', 375, b), s('t2', 'chime', 390, b), s('t3', 'thunder', 405, k)]),
      day(3, [
        s('w1', 'sunrise', 330, b),
        s('w2', 'chime', 345, b),
        s('w3', 'note', 350, b, { words: 'Swim today' }),
        s('w4', 'thunder', 360, k),
      ]),
      day(4, [s('h1', 'sunrise', 375, b), s('h2', 'chime', 390, b), s('h3', 'thunder', 405, k)]),
      day(5, [s('f1', 'sunrise', 420, b), s('f2', 'chime', 435, b)]),
      day(6, [s('s1', 'chime', 510, b, { choice: 1 })]),
      day(0, [s('u1', 'chime', 540, b, { choice: 1 }), s('u2', 'sunset', 1290, b), s('u3', 'rain', 1320, b)]),
    ],
    settings: { view: 'clocks', handScene: 'day' },
  };
}
