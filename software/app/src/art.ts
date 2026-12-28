// Every stone picture, by scene, size and type.
import type { ImageSourcePropType } from 'react-native';

import type { StoneType } from './model.ts';

type Set = Record<StoneType | 'plain', ImageSourcePropType[]>;

export const daySmall: Set = {
  sunrise: [require('../assets/stones/d0-sunrise.webp'), require('../assets/stones/d1-sunrise.webp'), require('../assets/stones/d2-sunrise.webp'), require('../assets/stones/d3-sunrise.webp'), require('../assets/stones/d4-sunrise.webp')],
  chime: [require('../assets/stones/d0-chime.webp'), require('../assets/stones/d1-chime.webp'), require('../assets/stones/d2-chime.webp'), require('../assets/stones/d3-chime.webp'), require('../assets/stones/d4-chime.webp')],
  thunder: [require('../assets/stones/d0-thunder.webp'), require('../assets/stones/d1-thunder.webp'), require('../assets/stones/d2-thunder.webp'), require('../assets/stones/d3-thunder.webp'), require('../assets/stones/d4-thunder.webp')],
  note: [require('../assets/stones/d0-note.webp'), require('../assets/stones/d1-note.webp'), require('../assets/stones/d2-note.webp'), require('../assets/stones/d3-note.webp'), require('../assets/stones/d4-note.webp')],
  rain: [require('../assets/stones/d0-rain.webp'), require('../assets/stones/d1-rain.webp'), require('../assets/stones/d2-rain.webp'), require('../assets/stones/d3-rain.webp'), require('../assets/stones/d4-rain.webp')],
  sunset: [require('../assets/stones/d0-sunset.webp'), require('../assets/stones/d1-sunset.webp'), require('../assets/stones/d2-sunset.webp'), require('../assets/stones/d3-sunset.webp'), require('../assets/stones/d4-sunset.webp')],
  tide: [require('../assets/stones/d0-tide.webp'), require('../assets/stones/d1-tide.webp'), require('../assets/stones/d2-tide.webp'), require('../assets/stones/d3-tide.webp'), require('../assets/stones/d4-tide.webp')],
  plain: [require('../assets/stones/d0-plain.webp'), require('../assets/stones/d1-plain.webp'), require('../assets/stones/d2-plain.webp'), require('../assets/stones/d3-plain.webp'), require('../assets/stones/d4-plain.webp')],
};

export const daySmallBase: Set = {
  sunrise: [require('../assets/stones/db0-sunrise.webp'), require('../assets/stones/db1-sunrise.webp'), require('../assets/stones/db2-sunrise.webp'), require('../assets/stones/db3-sunrise.webp'), require('../assets/stones/db4-sunrise.webp')],
  chime: [require('../assets/stones/db0-chime.webp'), require('../assets/stones/db1-chime.webp'), require('../assets/stones/db2-chime.webp'), require('../assets/stones/db3-chime.webp'), require('../assets/stones/db4-chime.webp')],
  thunder: [require('../assets/stones/db0-thunder.webp'), require('../assets/stones/db1-thunder.webp'), require('../assets/stones/db2-thunder.webp'), require('../assets/stones/db3-thunder.webp'), require('../assets/stones/db4-thunder.webp')],
  note: [require('../assets/stones/db0-note.webp'), require('../assets/stones/db1-note.webp'), require('../assets/stones/db2-note.webp'), require('../assets/stones/db3-note.webp'), require('../assets/stones/db4-note.webp')],
  rain: [require('../assets/stones/db0-rain.webp'), require('../assets/stones/db1-rain.webp'), require('../assets/stones/db2-rain.webp'), require('../assets/stones/db3-rain.webp'), require('../assets/stones/db4-rain.webp')],
  sunset: [require('../assets/stones/db0-sunset.webp'), require('../assets/stones/db1-sunset.webp'), require('../assets/stones/db2-sunset.webp'), require('../assets/stones/db3-sunset.webp'), require('../assets/stones/db4-sunset.webp')],
  tide: [require('../assets/stones/db0-tide.webp'), require('../assets/stones/db1-tide.webp'), require('../assets/stones/db2-tide.webp'), require('../assets/stones/db3-tide.webp'), require('../assets/stones/db4-tide.webp')],
  plain: [require('../assets/stones/db0-plain.webp'), require('../assets/stones/db1-plain.webp'), require('../assets/stones/db2-plain.webp'), require('../assets/stones/db3-plain.webp'), require('../assets/stones/db4-plain.webp')],
};

export const eveSmall: Set = {
  sunrise: [require('../assets/stones/e0-sunrise.webp'), require('../assets/stones/e1-sunrise.webp'), require('../assets/stones/e2-sunrise.webp'), require('../assets/stones/e3-sunrise.webp'), require('../assets/stones/e4-sunrise.webp')],
  chime: [require('../assets/stones/e0-chime.webp'), require('../assets/stones/e1-chime.webp'), require('../assets/stones/e2-chime.webp'), require('../assets/stones/e3-chime.webp'), require('../assets/stones/e4-chime.webp')],
  thunder: [require('../assets/stones/e0-thunder.webp'), require('../assets/stones/e1-thunder.webp'), require('../assets/stones/e2-thunder.webp'), require('../assets/stones/e3-thunder.webp'), require('../assets/stones/e4-thunder.webp')],
  note: [require('../assets/stones/e0-note.webp'), require('../assets/stones/e1-note.webp'), require('../assets/stones/e2-note.webp'), require('../assets/stones/e3-note.webp'), require('../assets/stones/e4-note.webp')],
  rain: [require('../assets/stones/e0-rain.webp'), require('../assets/stones/e1-rain.webp'), require('../assets/stones/e2-rain.webp'), require('../assets/stones/e3-rain.webp'), require('../assets/stones/e4-rain.webp')],
  sunset: [require('../assets/stones/e0-sunset.webp'), require('../assets/stones/e1-sunset.webp'), require('../assets/stones/e2-sunset.webp'), require('../assets/stones/e3-sunset.webp'), require('../assets/stones/e4-sunset.webp')],
  tide: [require('../assets/stones/e0-tide.webp'), require('../assets/stones/e1-tide.webp'), require('../assets/stones/e2-tide.webp'), require('../assets/stones/e3-tide.webp'), require('../assets/stones/e4-tide.webp')],
  plain: [require('../assets/stones/e0-plain.webp'), require('../assets/stones/e1-plain.webp'), require('../assets/stones/e2-plain.webp'), require('../assets/stones/e3-plain.webp'), require('../assets/stones/e4-plain.webp')],
};

export const dayTurn: Set = {
  sunrise: [require('../assets/stones/TD0-sunrise.webp'), require('../assets/stones/TD1-sunrise.webp'), require('../assets/stones/TD2-sunrise.webp'), require('../assets/stones/TD3-sunrise.webp'), require('../assets/stones/TD4-sunrise.webp'), require('../assets/stones/TD5-sunrise.webp'), require('../assets/stones/TD6-sunrise.webp'), require('../assets/stones/TD7-sunrise.webp'), require('../assets/stones/TD8-sunrise.webp'), require('../assets/stones/TD9-sunrise.webp'), require('../assets/stones/TD10-sunrise.webp'), require('../assets/stones/TD11-sunrise.webp')],
  chime: [require('../assets/stones/TD0-chime.webp'), require('../assets/stones/TD1-chime.webp'), require('../assets/stones/TD2-chime.webp'), require('../assets/stones/TD3-chime.webp'), require('../assets/stones/TD4-chime.webp'), require('../assets/stones/TD5-chime.webp'), require('../assets/stones/TD6-chime.webp'), require('../assets/stones/TD7-chime.webp'), require('../assets/stones/TD8-chime.webp'), require('../assets/stones/TD9-chime.webp'), require('../assets/stones/TD10-chime.webp'), require('../assets/stones/TD11-chime.webp')],
  thunder: [require('../assets/stones/TD0-thunder.webp'), require('../assets/stones/TD1-thunder.webp'), require('../assets/stones/TD2-thunder.webp'), require('../assets/stones/TD3-thunder.webp'), require('../assets/stones/TD4-thunder.webp'), require('../assets/stones/TD5-thunder.webp'), require('../assets/stones/TD6-thunder.webp'), require('../assets/stones/TD7-thunder.webp'), require('../assets/stones/TD8-thunder.webp'), require('../assets/stones/TD9-thunder.webp'), require('../assets/stones/TD10-thunder.webp'), require('../assets/stones/TD11-thunder.webp')],
  note: [require('../assets/stones/TD0-note.webp'), require('../assets/stones/TD1-note.webp'), require('../assets/stones/TD2-note.webp'), require('../assets/stones/TD3-note.webp'), require('../assets/stones/TD4-note.webp'), require('../assets/stones/TD5-note.webp'), require('../assets/stones/TD6-note.webp'), require('../assets/stones/TD7-note.webp'), require('../assets/stones/TD8-note.webp'), require('../assets/stones/TD9-note.webp'), require('../assets/stones/TD10-note.webp'), require('../assets/stones/TD11-note.webp')],
  rain: [require('../assets/stones/TD0-rain.webp'), require('../assets/stones/TD1-rain.webp'), require('../assets/stones/TD2-rain.webp'), require('../assets/stones/TD3-rain.webp'), require('../assets/stones/TD4-rain.webp'), require('../assets/stones/TD5-rain.webp'), require('../assets/stones/TD6-rain.webp'), require('../assets/stones/TD7-rain.webp'), require('../assets/stones/TD8-rain.webp'), require('../assets/stones/TD9-rain.webp'), require('../assets/stones/TD10-rain.webp'), require('../assets/stones/TD11-rain.webp')],
  sunset: [require('../assets/stones/TD0-sunset.webp'), require('../assets/stones/TD1-sunset.webp'), require('../assets/stones/TD2-sunset.webp'), require('../assets/stones/TD3-sunset.webp'), require('../assets/stones/TD4-sunset.webp'), require('../assets/stones/TD5-sunset.webp'), require('../assets/stones/TD6-sunset.webp'), require('../assets/stones/TD7-sunset.webp'), require('../assets/stones/TD8-sunset.webp'), require('../assets/stones/TD9-sunset.webp'), require('../assets/stones/TD10-sunset.webp'), require('../assets/stones/TD11-sunset.webp')],
  tide: [require('../assets/stones/TD0-tide.webp'), require('../assets/stones/TD1-tide.webp'), require('../assets/stones/TD2-tide.webp'), require('../assets/stones/TD3-tide.webp'), require('../assets/stones/TD4-tide.webp'), require('../assets/stones/TD5-tide.webp'), require('../assets/stones/TD6-tide.webp'), require('../assets/stones/TD7-tide.webp'), require('../assets/stones/TD8-tide.webp'), require('../assets/stones/TD9-tide.webp'), require('../assets/stones/TD10-tide.webp'), require('../assets/stones/TD11-tide.webp')],
  plain: [require('../assets/stones/TD0-plain.webp'), require('../assets/stones/TD1-plain.webp'), require('../assets/stones/TD2-plain.webp'), require('../assets/stones/TD3-plain.webp'), require('../assets/stones/TD4-plain.webp'), require('../assets/stones/TD5-plain.webp'), require('../assets/stones/TD6-plain.webp'), require('../assets/stones/TD7-plain.webp'), require('../assets/stones/TD8-plain.webp'), require('../assets/stones/TD9-plain.webp'), require('../assets/stones/TD10-plain.webp'), require('../assets/stones/TD11-plain.webp')],
};

export const eveTurn: Set = {
  sunrise: [require('../assets/stones/TE0-sunrise.webp'), require('../assets/stones/TE1-sunrise.webp'), require('../assets/stones/TE2-sunrise.webp'), require('../assets/stones/TE3-sunrise.webp'), require('../assets/stones/TE4-sunrise.webp'), require('../assets/stones/TE5-sunrise.webp'), require('../assets/stones/TE6-sunrise.webp'), require('../assets/stones/TE7-sunrise.webp'), require('../assets/stones/TE8-sunrise.webp'), require('../assets/stones/TE9-sunrise.webp'), require('../assets/stones/TE10-sunrise.webp'), require('../assets/stones/TE11-sunrise.webp')],
  chime: [require('../assets/stones/TE0-chime.webp'), require('../assets/stones/TE1-chime.webp'), require('../assets/stones/TE2-chime.webp'), require('../assets/stones/TE3-chime.webp'), require('../assets/stones/TE4-chime.webp'), require('../assets/stones/TE5-chime.webp'), require('../assets/stones/TE6-chime.webp'), require('../assets/stones/TE7-chime.webp'), require('../assets/stones/TE8-chime.webp'), require('../assets/stones/TE9-chime.webp'), require('../assets/stones/TE10-chime.webp'), require('../assets/stones/TE11-chime.webp')],
  thunder: [require('../assets/stones/TE0-thunder.webp'), require('../assets/stones/TE1-thunder.webp'), require('../assets/stones/TE2-thunder.webp'), require('../assets/stones/TE3-thunder.webp'), require('../assets/stones/TE4-thunder.webp'), require('../assets/stones/TE5-thunder.webp'), require('../assets/stones/TE6-thunder.webp'), require('../assets/stones/TE7-thunder.webp'), require('../assets/stones/TE8-thunder.webp'), require('../assets/stones/TE9-thunder.webp'), require('../assets/stones/TE10-thunder.webp'), require('../assets/stones/TE11-thunder.webp')],
  note: [require('../assets/stones/TE0-note.webp'), require('../assets/stones/TE1-note.webp'), require('../assets/stones/TE2-note.webp'), require('../assets/stones/TE3-note.webp'), require('../assets/stones/TE4-note.webp'), require('../assets/stones/TE5-note.webp'), require('../assets/stones/TE6-note.webp'), require('../assets/stones/TE7-note.webp'), require('../assets/stones/TE8-note.webp'), require('../assets/stones/TE9-note.webp'), require('../assets/stones/TE10-note.webp'), require('../assets/stones/TE11-note.webp')],
  rain: [require('../assets/stones/TE0-rain.webp'), require('../assets/stones/TE1-rain.webp'), require('../assets/stones/TE2-rain.webp'), require('../assets/stones/TE3-rain.webp'), require('../assets/stones/TE4-rain.webp'), require('../assets/stones/TE5-rain.webp'), require('../assets/stones/TE6-rain.webp'), require('../assets/stones/TE7-rain.webp'), require('../assets/stones/TE8-rain.webp'), require('../assets/stones/TE9-rain.webp'), require('../assets/stones/TE10-rain.webp'), require('../assets/stones/TE11-rain.webp')],
  sunset: [require('../assets/stones/TE0-sunset.webp'), require('../assets/stones/TE1-sunset.webp'), require('../assets/stones/TE2-sunset.webp'), require('../assets/stones/TE3-sunset.webp'), require('../assets/stones/TE4-sunset.webp'), require('../assets/stones/TE5-sunset.webp'), require('../assets/stones/TE6-sunset.webp'), require('../assets/stones/TE7-sunset.webp'), require('../assets/stones/TE8-sunset.webp'), require('../assets/stones/TE9-sunset.webp'), require('../assets/stones/TE10-sunset.webp'), require('../assets/stones/TE11-sunset.webp')],
  tide: [require('../assets/stones/TE0-tide.webp'), require('../assets/stones/TE1-tide.webp'), require('../assets/stones/TE2-tide.webp'), require('../assets/stones/TE3-tide.webp'), require('../assets/stones/TE4-tide.webp'), require('../assets/stones/TE5-tide.webp'), require('../assets/stones/TE6-tide.webp'), require('../assets/stones/TE7-tide.webp'), require('../assets/stones/TE8-tide.webp'), require('../assets/stones/TE9-tide.webp'), require('../assets/stones/TE10-tide.webp'), require('../assets/stones/TE11-tide.webp')],
  plain: [require('../assets/stones/TE0-plain.webp'), require('../assets/stones/TE1-plain.webp'), require('../assets/stones/TE2-plain.webp'), require('../assets/stones/TE3-plain.webp'), require('../assets/stones/TE4-plain.webp'), require('../assets/stones/TE5-plain.webp'), require('../assets/stones/TE6-plain.webp'), require('../assets/stones/TE7-plain.webp'), require('../assets/stones/TE8-plain.webp'), require('../assets/stones/TE9-plain.webp'), require('../assets/stones/TE10-plain.webp'), require('../assets/stones/TE11-plain.webp')],
};

export const dayLarge: Record<StoneType | 'plain', ImageSourcePropType> = {
  sunrise: require('../assets/stones/D-sunrise.webp'),
  chime: require('../assets/stones/D-chime.webp'),
  thunder: require('../assets/stones/D-thunder.webp'),
  note: require('../assets/stones/D-note.webp'),
  rain: require('../assets/stones/D-rain.webp'),
  sunset: require('../assets/stones/D-sunset.webp'),
  tide: require('../assets/stones/D-tide.webp'),
  plain: require('../assets/stones/D-plain.webp'),
};

export const eveLarge: Record<StoneType | 'plain', ImageSourcePropType> = {
  sunrise: require('../assets/stones/E-sunrise.webp'),
  chime: require('../assets/stones/E-chime.webp'),
  thunder: require('../assets/stones/E-thunder.webp'),
  note: require('../assets/stones/E-note.webp'),
  rain: require('../assets/stones/E-rain.webp'),
  sunset: require('../assets/stones/E-sunset.webp'),
  tide: require('../assets/stones/E-tide.webp'),
  plain: require('../assets/stones/E-plain.webp'),
};

export const eveLargeBase: Record<StoneType | 'plain', ImageSourcePropType> = {
  sunrise: require('../assets/stones/EB-sunrise.webp'),
  chime: require('../assets/stones/EB-chime.webp'),
  thunder: require('../assets/stones/EB-thunder.webp'),
  note: require('../assets/stones/EB-note.webp'),
  rain: require('../assets/stones/EB-rain.webp'),
  sunset: require('../assets/stones/EB-sunset.webp'),
  tide: require('../assets/stones/EB-tide.webp'),
  plain: require('../assets/stones/EB-plain.webp'),
};

/** Plain stones to stand the turning stone on. */
export const under = {
  day: [require('../assets/stones/TD1-plain.webp'), require('../assets/stones/TD11-plain.webp')],
  evening: [require('../assets/stones/TE1-plain.webp'), require('../assets/stones/TE11-plain.webp')],
};

export const rooms = {
  day: { off: require('../assets/rooms/day-off.webp'), warm: require('../assets/rooms/day-warm.webp'), white: require('../assets/rooms/day-white.webp') },
  evening: { off: require('../assets/rooms/evening-off.webp'), warm: require('../assets/rooms/evening-warm.webp'), white: require('../assets/rooms/evening-white.webp') },
};

export const backs = {
  floor: require('../assets/rooms/floor.webp'),
  shelf: require('../assets/rooms/shelf.webp'),
  shelfbig: require('../assets/rooms/shelfbig.webp'),
  blank: require('../assets/rooms/blank.webp'),
};
