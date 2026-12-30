import * as Haptics from 'expo-haptics';
import { useEffect, useRef, useState } from 'react';
import { Image, PanResponder, StyleSheet, View } from 'react-native';
import Svg, { Circle, G, Path, Text as SvgText } from 'react-native-svg';

import { rooms } from '../art.ts';
import { clockTime, momentAt, spans, stopClock, upcoming } from '../logic.ts';
import { DAYS, STOP_INFO, type VakState } from '../model.ts';
import { Nav, type Go } from '../Nav.tsx';
import { onStage, Stage, Tap, Title, useScene, Voice, Words } from '../Stage.tsx';
import { INK, LIGHT, LINE, words } from '../theme.ts';

// The clock's screen in each picture: top left, top right and bottom left corners.
const SCREEN = {
  day: [[129.3, 319], [278.6, 295], [129.3, 442]],
  evening: [[133.9, 325.6], [273, 317], [133.9, 440]],
};
const FROM = 45;
const LONG = 300;
// A short morning plays at an easy pace; a long one still ends within a quarter of a minute.
const pace = (minutes: number) => Math.min(170, 14000 / minutes);
// While something rings, time slows down so there is a chance to stop it.
const RINGING_PACE = 1300;

export function Room({ state, now, go }: { state: VakState; now: Date; go: Go }) {
  const { scene } = useScene();
  const up = upcoming(state.cairns, now)[0];
  const [which, setWhich] = useState(0);
  const all = up ? spans(up.cairn) : [];
  const span = all[Math.min(which, all.length - 1)];
  const [t, setT] = useState(span?.from ?? 0);
  const [playing, setPlaying] = useState(true);
  const [inBedFrom, setInBedFrom] = useState<number>();
  const [stopped, setStopped] = useState<string[]>([]);
  const live = useRef({ span, loud: false, ringing: false });
  live.current.span = span;

  useEffect(() => {
    if (!span || !playing) return;
    let last = Date.now();
    let next = t >= span.to ? span.from : t;
    if (next === span.from) setStopped([]);
    const timer = setInterval(() => {
      next += (Date.now() - last) / (live.current.ringing ? RINGING_PACE : pace(span.to - span.from));
      last = Date.now();
      setT(Math.min(span.to, next));
      if (next >= span.to) setPlaying(false);
    }, 40);
    return () => clearInterval(timer);
    // Starting again reads the time once; it must not restart on every tick.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [playing, which, span?.from, span?.to]);

  const pan = useRef(
    PanResponder.create({
      onStartShouldSetPanResponder: () => true,
      onMoveShouldSetPanResponder: () => true,
      onPanResponderGrant: (e) => {
        setPlaying(false);
        drag(onStage(e.nativeEvent.locationX));
      },
      onPanResponderMove: (e) => drag(onStage(e.nativeEvent.locationX)),
    }),
  ).current;
  function drag(x: number) {
    const s = live.current.span;
    if (s) setT(s.from + Math.max(0, Math.min(1, (x - 25) / LONG)) * (s.to - s.from));
  }

  const minute = Math.floor(t);
  const m = up && span ? momentAt(state, up.cairn, up.date, span, t, inBedFrom, stopped) : undefined;
  const loud = !!m?.loud;
  const ringing = m?.ringing;
  live.current.ringing = !!ringing;
  // Going back to before you lay down puts you on your feet again.
  useEffect(() => {
    if (inBedFrom !== undefined && t < inBedFrom) setInBedFrom(undefined);
  }, [t, inBedFrom]);
  // Going back to before a stone rang lets it ring again, and so does getting out of bed for a tide.
  useEffect(() => {
    const still = stopped.filter((id) => up?.cairn.stones.some((x) => x.id === id && (x.type === 'tide' ? inBedFrom !== undefined : t >= x.at)));
    if (still.length < stopped.length) setStopped(still);
  }, [t, stopped, inBedFrom, up]);
  useEffect(() => {
    if (loud && !live.current.loud) Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning).catch(() => {});
    live.current.loud = loud;
  }, [loud]);

  const set = rooms[scene];
  if (!up || !span || !m) {
    return (
      <Stage back={set.off}>
        <Title>Vak</Title>
        <Voice fact="Nothing to try yet." hint="Build a cairn first." />
        <Nav here="room" go={go} />
      </Stage>
    );
  }
  const inBed = inBedFrom !== undefined && t >= inBedFrom;
  const x = FROM + (LONG * (t - span.from)) / (span.to - span.from);
  const c = words(scene);
  const [a, b, d] = SCREEN[scene];
  // A 100 by 75 drawing, laid onto the clock's screen.
  const lay = [(b[0] - a[0]) / 100, (b[1] - a[1]) / 100, (d[0] - a[0]) / 75, (d[1] - a[1]) / 75, a[0], a[1]];
  const weekday = DAYS[up.date.getDay()];
  return (
    <Stage back={set.off}>
      <Image source={set[m.white ? 'white' : 'warm']} fadeDuration={0} style={[styles.lit, { opacity: m.light ** 0.8 }]} />
      <Svg width={390} height={844} style={StyleSheet.absoluteFill} pointerEvents="none">
        <G transform={`matrix(${lay.join(' ')})`}>
          <SvgText x={50} y={m.screen ? 38 : 44} fontSize={34} fontFamily={LIGHT} fill={INK} textAnchor="middle">{clockTime(minute)}</SvgText>
          <SvgText x={50} y={m.screen ? 57 : 60} fontSize={m.screen ? 11 : 9} fontFamily={LINE} fill={INK} textAnchor="middle">{m.screen ?? weekday}</SvgText>
        </G>
      </Svg>
      <Title>Vak</Title>
      <Voice fact={`It is ${clockTime(minute)} on ${weekday}.`} hint={m.says} />
      {all.length > 1 && all.map((s, i) => (
        <Tap key={s.name} x={30 + i * 100} y={226} width={95} soft={s.name !== span.name} onPress={() => {
          setWhich(i);
          setInBedFrom(undefined);
          setStopped([]);
          setT(s.from);
          setPlaying(true);
        }}>{s.name}</Tap>
      ))}
      {ringing && (
        <Tap x={205} y={226} width={180} onPress={() => {
          setStopped(stopClock(up.cairn, ringing, t, stopped));
          setPlaying(true);
        }}>{STOP_INFO[ringing.stop ?? 'move'].act}</Tap>
      )}
      {m.watching && !ringing && (
        <Tap x={inBed ? 262 : 232} y={226} width={150} onPress={() => {
          setInBedFrom(inBed ? undefined : t);
          setPlaying(true);
        }}>{inBed ? 'Get up' : 'Lie back down'}</Tap>
      )}
      <Svg width={390} height={60} style={{ position: 'absolute', top: 660 }} pointerEvents="none">
        <Path d={`M${FROM} 30H${FROM + LONG}`} stroke={c} strokeWidth={2} strokeLinecap="round" />
        <Circle cx={x} cy={30} r={12} fill={c} />
      </Svg>
      <Words x={30} y={724} size={15}>{clockTime(span.from)}</Words>
      <Words x={328} y={724} size={15} width={60}>{clockTime(span.to)}</Words>
      <View
        {...pan.panHandlers}
        accessible
        accessibilityRole="adjustable"
        accessibilityLabel="Time in the room"
        accessibilityValue={{ text: `${clockTime(minute)}. ${m.says}` }}
        accessibilityActions={[{ name: 'increment' }, { name: 'decrement' }]}
        onAccessibilityAction={(e) => {
          setPlaying(false);
          setT(Math.max(span.from, Math.min(span.to, minute + (e.nativeEvent.actionName === 'increment' ? 5 : -5))));
        }}
        style={{ position: 'absolute', left: FROM - 25, width: LONG + 50, top: 660, height: 60 }}
      />
      <Nav here="room" go={go} />
    </Stage>
  );
}

const styles = StyleSheet.create({ lit: { position: 'absolute', left: -85, top: -98, width: 560, height: 1040 } });
