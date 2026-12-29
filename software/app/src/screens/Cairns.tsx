import { Image, Pressable, ScrollView, View } from 'react-native';
import Svg, { Defs, Ellipse, G, Path, RadialGradient, Stop, Text as SvgText } from 'react-native-svg';

import { backs, daySmall, daySmallBase, eveSmall } from '../art.ts';
import { clockTime, dayName, freeDays, hasBedSensor, inOrder, rests, stoneLines, upcoming, wakeAt, type Upcoming } from '../logic.ts';
import { sideMatrix, Sign } from '../marks.tsx';
import { DAYS, type Stone, type VakState } from '../model.ts';
import { Stage, Title, useScene, Voice } from '../Stage.tsx';
import { LIGHT, LINE, onStone, words } from '../theme.ts';
import { Nav, type Go } from '../Nav.tsx';

const PITCH = 136;
const TURNS = [0, 8, -6, 10, -8];
const EVE_TURNS = [0, 7, -5, 9, -7];

export function Cairns({ state, now, go }: { state: VakState; now: Date; go: Go }) {
  const { scene } = useScene();
  const day = scene === 'day';
  const list = upcoming(state.cairns, now);
  const free = freeDays(state);
  const wide = 60 + 88 + PITCH * (list.length + (free.length ? 1 : 0)) + 50;
  // Nearer cairns stand in front, so they are drawn last.
  const order = list.map((_, i) => i).sort((a, b) => (day ? (a % 2) - (b % 2) : 0) || a - b);
  const first = list[0];
  return (
    <Stage back={day ? backs.floor : backs.shelf}>
      <Title>Vak</Title>
      <Voice
        fact={first ? `${dayName(first)} starts at ${clockTime(inOrder(first.cairn.stones)[0].at)}.` : 'No cairns yet.'}
        hint={first ? 'Tap a cairn to change it.' : 'Tap the empty place to begin.'}
      />
      <ScrollView horizontal showsHorizontalScrollIndicator={false} style={{ position: 'absolute', left: -60, width: 510, top: 210, height: 480 }} contentContainerStyle={{ width: Math.max(wide, 510), height: 480 }}>
        {!day && first && (
          <Svg width={460} height={420} style={{ position: 'absolute', left: 60 + 88 - 230, top: -20 }} pointerEvents="none">
            <Defs>
              <RadialGradient id="glow" cx="50%" cy="50%" rx="50%" ry="50%">
                <Stop offset="0" stopColor="#E8A468" stopOpacity={0.5} />
                <Stop offset="0.45" stopColor="#D08A54" stopOpacity={0.2} />
                <Stop offset="1" stopColor="#D08A54" stopOpacity={0} />
              </RadialGradient>
            </Defs>
            <Ellipse cx={230} cy={210} rx={225} ry={200} fill="url(#glow)" />
          </Svg>
        )}
        {order.map((i) => (
          <SmallCairn key={list[i].cairn.id} state={state} up={list[i]} x={60 + 88 + PITCH * i} low={day && i % 2 === 1} onPress={() => go({ name: 'cairn', cairnId: list[i].cairn.id })} />
        ))}
        {free.length > 0 && <EmptyPlace x={60 + 88 + PITCH * list.length} low={day && list.length % 2 === 1} onPress={() => go({ name: 'newDay' })} />}
      </ScrollView>
      <Nav here="cairns" go={go} />
    </Stage>
  );
}

function SmallCairn({ state, up, x, low, onPress }: { state: VakState; up: Upcoming; x: number; low: boolean; onPress: () => void }) {
  const { scene } = useScene();
  const day = scene === 'day';
  const stones = inOrder(up.cairn.stones);
  const n = stones.length;
  const quiet = (s: Stone) => rests(s, up.date) || (s.type === 'tide' && !hasBedSensor(state));
  const time = clockTime(wakeAt(up.cairn));
  const name = up.inDays === 0 ? 'Today' : DAYS[up.date.getDay()].slice(0, 3);
  const spoken = `${dayName(up)}, ${time}. ${stones.map((s) => stoneLines(state, s, rests(s, up.date)).join(' ')).join(' ')}`;
  const g = day ? { w: 250, h: 190, step: 22.8, unit: 148, el: 48, base: low ? 299 : 194 } : { w: 170, h: 90, step: 39.6, unit: 119, el: 12, base: 333 };
  const top = g.base - (n - 1) * g.step;
  const onTop = onStone('day', quiet(stones[0]) ? 'plain' : stones[0].type);
  return (
    <View pointerEvents="box-none" style={{ position: 'absolute', left: x - g.w / 2, top: 0, width: g.w, height: 480 }}>
      {[...stones.keys()].reverse().map((i) => {
        const s = stones[i];
        const level = n - 1 - i;
        const y = g.base - level * g.step;
        const skin = quiet(s) ? 'plain' : s.type;
        const picture = day ? (level === 0 ? daySmallBase : daySmall)[skin][i] : eveSmall[skin][level];
        const radius = day ? 0.45 + 0.05 * i : 0.52 - 0.05 * level;
        const turn = day ? TURNS[i] : EVE_TURNS[level];
        return (
          <View key={s.id} pointerEvents="none" style={{ position: 'absolute', left: 0, top: y - g.h / 2 }}>
            <Image source={picture} fadeDuration={0} style={{ width: g.w, height: g.h }} />
            <Svg width={g.w} height={g.h} style={{ position: 'absolute' }}>
              <Sign type={s.type} color={onStone(scene, skin)} matrix={sideMatrix(-90 + turn, radius * 0.866, g.unit, g.el, g.w / 2, g.h / 2)} size={day ? 0.78 : 0.95} />
            </Svg>
          </View>
        );
      })}
      <Svg width={g.w} height={480} style={{ position: 'absolute' }} pointerEvents="none">
        {day ? (
          <G transform={`translate(${g.w / 2} ${top - 11}) scale(1 .85)`}>
            <SvgText y={7} fontSize={36} fontFamily={LIGHT} fill={onTop} textAnchor="middle">{time}</SvgText>
            <SvgText y={31} fontSize={18} fontFamily={LINE} fill={onTop} textAnchor="middle">{name}</SvgText>
          </G>
        ) : (
          <G transform={`translate(${g.w / 2} ${top - 36})`}>
            <SvgText y={-34} fontSize={34} fontFamily={LIGHT} fill={words(scene)} textAnchor="middle">{time}</SvgText>
            <SvgText y={-10} fontSize={17} fontFamily={LINE} fill={words(scene)} textAnchor="middle">{name}</SvgText>
          </G>
        )}
      </Svg>
      <Pressable accessibilityRole="button" accessibilityLabel={spoken} onPress={onPress} style={{ position: 'absolute', left: g.w / 2 - 64, width: 128, top: top - (day ? 58 : 105), height: g.base - top + (day ? 125 : 150) }} />
    </View>
  );
}

function EmptyPlace({ x, low, onPress }: { x: number; low: boolean; onPress: () => void }) {
  const { scene } = useScene();
  const day = scene === 'day';
  const y = day ? (low ? 310 : 205) : 352;
  const flat = day ? 0.743 : 0.3;
  return (
    <Pressable accessibilityRole="button" accessibilityLabel="Add a cairn" onPress={onPress} style={{ position: 'absolute', left: x - 70, top: y - 60, width: 140, height: 120 }}>
      <Svg width={140} height={120}>
        <G transform={`translate(70 60) scale(1 ${flat})`}>
          <Path d="M62 0L31 53.7H-31L-62 0L-31 -53.7H31Z" fill="none" stroke={words(scene)} strokeOpacity={0.6} strokeWidth={1.8} strokeLinejoin="round" />
          <Path d="M-11 0H11M0 -11V11" stroke={words(scene)} strokeWidth={2.4} strokeLinecap="round" />
        </G>
      </Svg>
    </Pressable>
  );
}
