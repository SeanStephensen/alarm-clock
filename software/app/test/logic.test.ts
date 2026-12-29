import assert from 'node:assert/strict';
import { test } from 'node:test';
import * as L from '../src/logic.ts';
import { firstState, MAX_STONES } from '../src/model.ts';
import { sunTimes } from '../src/sun.ts';

const mon = (h: number, m = 0) => new Date(2026, 11, 28, h, m); // a Monday
const get = (s: ReturnType<typeof firstState>, d: number) => s.cairns.find((c) => c.weekday === d)!;

test('times read like a clock', () => {
  assert.deepEqual([0, 390, 720, 785, 1439].map(L.clockTime), ['12:00', '6:30', '12:00', '1:05', '11:59']);
});

test('the soonest cairn comes first and moves on once it is over', () => {
  const s = firstState();
  assert.deepEqual(L.upcoming(s.cairns, mon(5)).map((u) => u.cairn.weekday), [1, 2, 3, 4, 5, 6, 0]);
  assert.equal(L.upcoming(s.cairns, mon(6, 40))[0].inDays, 0, 'kitchen still to come at 6:45');
  const after = L.upcoming(s.cairns, mon(9));
  assert.equal(L.dayName(after[0]), 'Tomorrow');
  assert.equal(after.at(-1)!.inDays, 7);
});

test('turning the waking stone carries the morning with it', () => {
  const s = L.turn(firstState(), 'day-1', 'm2', 30);
  assert.deepEqual(get(s, 1).stones.map((x) => x.at), [405, 420, 435]);
  assert.deepEqual(get(s, 2).stones.map((x) => x.at), [375, 390, 405], 'other days stay put');
});

test('turning any other stone moves only that stone', () => {
  assert.deepEqual(get(L.turn(firstState(), 'day-1', 'm3', 10), 1).stones.map((x) => x.at), [375, 390, 415]);
});

test('an evening stone does not move with the morning', () => {
  const s = L.addStone(firstState(), 'day-1', 'rain')[0];
  assert.equal(get(L.turn(s, 'day-1', 'm2', 60), 1).stones.at(-1)!.at, 1320);
});

test('a turn stops at midnight and keeps the gaps', () => {
  const s = L.turn(firstState(), 'day-1', 'm2', -1000);
  assert.deepEqual(get(s, 1).stones.map((x) => x.at), [0, 15, 30]);
  const late = L.turn(firstState(), 'day-1', 'm2', 1000);
  assert.deepEqual(get(late, 1).stones.map((x) => x.at), [685, 700, 715]);
});

test('resting the bedroom leaves the kitchen armed, and only for that date', () => {
  const s = L.editStone(firstState(), 'day-1', 'm2', { restsOn: L.dateKey(mon(0)) });
  const c = get(s, 1);
  const span = L.spans(c)[0];
  assert.equal(L.momentAt(s, c, mon(0), span, 392).says, 'Your sunrise is all the way up.');
  assert.equal(L.momentAt(s, c, mon(0), span, 405).loud, true);
  assert.equal(L.rests(c.stones[1], new Date(2027, 0, 4)), false);
});

test('the sunrise climbs and is full when you wake', () => {
  const s = firstState();
  const c = get(s, 1);
  const span = L.spans(c)[0];
  const at = (t: number) => L.momentAt(s, c, mon(0), span, t).light;
  assert.equal(at(370), 0);
  assert.ok(Math.abs(at(382) - 7 / 15) < 1e-9);
  assert.equal(at(390), 1);
});

test('the sunset starts lit and ends dark', () => {
  const s = firstState();
  const c = get(s, 0);
  const eve = L.spans(c)[1];
  assert.equal(eve.name, 'Evening');
  assert.equal(L.momentAt(s, c, mon(0), eve, 1280).light, 1);
  assert.equal(L.momentAt(s, c, mon(0), eve, 1320).light, 0);
});

test('lifting the last stone removes the cairn and frees the day', () => {
  const s = L.removeStone(firstState(), 'day-6', 's1');
  assert.deepEqual(L.freeDays(s), [6]);
  assert.equal(L.addCairn(s, 6)[0].cairns.length, 7);
});

test('new stones land next to the wake-up, and thunder goes to the kitchen', () => {
  const [s, id] = L.addStone(firstState(), 'day-6', 'thunder');
  const x = get(s, 6).stones.find((q) => q.id === id)!;
  assert.deepEqual([x.at, x.clockId], [525, 'kitchen']);
  assert.ok(get(s, 6).stones.length <= MAX_STONES);
});

test('the view follows the rule that was picked', () => {
  const s = firstState();
  assert.equal(L.sceneAt(s, mon(6)).scene, 'evening');
  assert.equal(L.sceneAt(s, mon(12)).scene, 'day');
  assert.deepEqual(L.sceneAt(s, mon(23, 30)), { scene: 'evening', night: true });
  assert.equal(L.sceneAt({ ...s, settings: { view: 'hand', handScene: 'evening' } }, mon(12)).scene, 'evening');
});

test('sunrise and sunset match a published almanac', () => {
  // Greenwich, 21 June and 21 December: 03:43 to 20:21 and 08:04 to 15:53, in UTC.
  const near = (day: Date, rise: number, set: number) => {
    const r = sunTimes(day, 51.48, 0) as { rise: number; set: number };
    const off = day.getTimezoneOffset();
    assert.ok(Math.abs(r.rise + off - rise) <= 4, `rise ${r.rise + off}`);
    assert.ok(Math.abs(r.set + off - set) <= 4, `set ${r.set + off}`);
  };
  near(new Date(2026, 5, 21), 223, 1221);
  near(new Date(2026, 11, 21), 484, 953);
  assert.equal(sunTimes(new Date(2026, 5, 21), 80, 0), 'up');
  assert.equal(sunTimes(new Date(2026, 11, 21), 80, 0), 'down');
});

const withTide = () => {
  const [s, id] = L.addStone(L.setBedSensor(firstState(), true), 'day-1', 'tide');
  return { s, id, c: get(s, 1), span: L.spans(get(s, 1))[0] };
};

test('a tide stone is offered only with a sensor, and once in a cairn', () => {
  const none = firstState();
  assert.equal(L.offered(none, get(none, 1)).includes('tide'), false);
  const { s, c } = withTide();
  assert.equal(L.offered(s, c).includes('tide'), false);
  assert.equal(L.offered(s, get(s, 2)).includes('tide'), true);
});

test('lying back down wakes you again after the wait, until the cutoff', () => {
  const { s, id, c, span } = withTide();
  assert.equal(c.stones.at(-1)!.at, 540);
  const says = (t: number, down?: number) => L.momentAt(s, c, mon(0), span, t, down).says;
  assert.equal(says(430, 430), 'You are back in bed.');
  assert.equal(says(434, 430), 'You are back in bed.');
  assert.equal(says(435, 430), 'Up again. The bell rings.');
  assert.equal(L.tideWakesAt(c.stones, 535), 540);
  assert.equal(L.tideWakesAt(c.stones, 536), undefined, 'too late to matter');
  const loud = L.editStone(s, 'day-1', id, { choice: 1, lasts: 10 });
  assert.equal(L.momentAt(loud, get(loud, 1), mon(0), span, 440, 430).loud, true);
});

test('never getting up counts too, once the last alarm is over', () => {
  // The kitchen goes loud at 6:45, so the wait starts at 6:50.
  assert.equal(L.tideWakesAt(withTide().c.stones, 380), 415);
});

test('without a sensor a tide stone does nothing, and the rest is the same', () => {
  const { s, c, span } = withTide();
  const off = L.setBedSensor(s, false);
  const plain = firstState();
  for (let t = span.from; t <= span.to; t++) {
    assert.deepEqual(L.momentAt(off, c, mon(0), span, t, 430), L.momentAt(plain, get(plain, 1), mon(0), span, t));
  }
});

test('an app saved before the sensor existed still works', () => {
  const old = JSON.parse(JSON.stringify(firstState()));
  delete old.groups[0].bedSensor;
  assert.equal(L.hasBedSensor(old), false);
});
