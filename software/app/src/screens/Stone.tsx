import * as Haptics from 'expo-haptics';
import { useEffect, useRef, useState } from 'react';
import { Image, PanResponder, StyleSheet, TextInput, View } from 'react-native';
import Svg, { G, Text as SvgText } from 'react-native-svg';

import { backs, dayTurn, eveTurn, under } from '../art.ts';
import { clockTime, dateKey, editStone, hasBedSensor, leads, removeStone, rests, STEP, stoneLines, turn, upcoming } from '../logic.ts';
import { sideMatrix, Sign } from '../marks.tsx';
import { RINGS, STOP_INFO, STOPS, TYPE_INFO, type Stone, type VakState } from '../model.ts';
import type { Go } from '../Nav.tsx';
import { Logo, onStage, Shade, Stage, Tap, Title, useScene, Voice } from '../Stage.tsx';
import { LIGHT, LINE, onStone, words } from '../theme.ts';

const FACE = 60;
const TURN_PER_POINT = 0.36;

export function StoneScreen({ state, now, cairnId, stoneId, update, go }: {
  state: VakState; now: Date; cairnId: string; stoneId: string; update: (f: (s: VakState) => VakState) => void; go: Go;
}) {
  const { scene } = useScene();
  const day = scene === 'day';
  const before = useRef(JSON.stringify(state.cairns));
  const up = upcoming(state.cairns, now).find((u) => u.cairn.id === cairnId);
  const stone = up?.cairn.stones.find((s) => s.id === stoneId);
  if (!up || !stone) return null;
  const info = TYPE_INFO[stone.type];
  const resting = rests(stone, up.date);
  const asleep = stone.type === 'tide' && !hasBedSensor(state);
  const edit = (more: Partial<Stone>) => update((s) => editStone(s, cairnId, stoneId, more));
  const room = state.clocks.find((c) => c.id === stone.clockId)?.room.toLowerCase();
  const back = { name: 'cairn', cairnId } as const;
  const leave = () => go(JSON.stringify(state.cairns) === before.current ? back : { name: 'saving', next: back });

  const lines: { text: string; next: () => void }[] = [];
  const choose = () => {
    if (!info.choices.length) return;
    const i = stone.choice ?? 0;
    lines.push({ text: info.choices[i], next: () => edit({ choice: (i + 1) % info.choices.length }) });
  };
  if (stone.type !== 'tide') choose();
  if (info.lasts) {
    const all = info.lasts;
    const m = stone.lasts ?? all[0];
    const text = { sunrise: `It climbs for ${m} minutes.`, sunset: `It takes ${m} minutes.`, tide: `It waits ${m} minutes.` }[stone.type as string] ?? `It fades after ${m} minutes.`;
    lines.push({ text, next: () => edit({ lasts: all[(all.indexOf(m) + 1) % all.length] }) });
  }
  if (stone.type === 'tide') choose();
  if (state.clocks.length > 1) {
    const i = state.clocks.findIndex((c) => c.id === stone.clockId);
    lines.push({ text: `It is in the ${room}.`, next: () => edit({ clockId: state.clocks[(i + 1) % state.clocks.length].id }) });
  }

  if (RINGS.includes(stone.type)) {
    const stop = stone.stop ?? 'move';
    lines.push({ text: STOP_INFO[stop].rule, next: () => edit({ stop: STOPS[(STOPS.indexOf(stop) + 1) % STOPS.length] }) });
  }

  return (
    <Stage back={day ? backs.floor : backs.shelfbig}>
      <Turning
        stone={stone}
        resting={resting || asleep}
        onTurn={(by) => update((s) => turn(s, cairnId, stoneId, by))}
      />
      {!day && <Shade />}
      <Title onBack={leave}>{info.name}</Title>
      <Voice
        fact={stoneLines(state, stone, resting).join(' ')}
        hint={asleep ? 'Turn one on in Settings.' : leads(up.cairn, stoneId) ? 'Turn it. The others follow.' : 'Turn the stone to change it.'}
      />
      {stone.type === 'note' && (
        <TextInput
          value={stone.words}
          onChangeText={(w) => edit({ words: w })}
          placeholder="Write your note here"
          placeholderTextColor={day ? '#5B5A55' : '#C9C6BE'}
          accessibilityLabel="The words on the screen"
          maxLength={24}
          returnKeyType="done"
          style={[styles.note, { color: words(scene), borderBottomColor: words(scene) }]}
        />
      )}
      {lines.map((l, i) => (
        <Tap key={i} x={30} y={(stone.type === 'note' ? 292 : 242) + i * 35} width={330} size={21} onPress={l.next}>{l.text}</Tap>
      ))}
      <Tap x={30} y={764} width={165} onPress={() => edit({ restsOn: resting ? undefined : dateKey(up.date) })}>
        {resting ? 'Wake it again' : 'Rest it this once'}
      </Tap>
      <Tap x={222} y={764} width={150} onPress={() => {
        const last = up.cairn.stones.length === 1;
        update((s) => removeStone(s, cairnId, stoneId));
        go({ name: 'saving', next: last ? { name: 'cairns' } : back });
      }}>Take it away</Tap>
      <Logo />
    </Stage>
  );
}

const DAY = { w: 300, h: 300, unit: 250, el: 42, a: 0.433, y: 496, step: 46, front: 36, side: 19 };
const EVE = { w: 350, h: 170, unit: 315, el: 9, a: 0.4157, y: 510, step: 112, front: 58, side: 24 };

/** The stone you turn: each side holds a time, five minutes apart. */
function Turning({ stone, resting, onTurn }: { stone: Stone; resting: boolean; onTurn: (by: number) => void }) {
  const { scene } = useScene();
  const day = scene === 'day';
  const g = day ? DAY : EVE;
  const [rot, setRot] = useState(0);
  const live = useRef({ rot: 0, side: 0, frame: 0, onTurn });
  live.current.onTurn = onTurn;

  const move = (r: number) => {
    live.current.rot = r;
    const side = Math.round(r / FACE);
    if (side !== live.current.side) {
      live.current.side = side;
      Haptics.selectionAsync().catch(() => {});
    }
    setRot(r);
  };
  const settle = (to: number) => {
    cancelAnimationFrame(live.current.frame);
    const from = live.current.rot;
    const start = Date.now();
    const ms = Math.min(700, 180 + Math.abs(to - from) * 1.6);
    const go = () => {
      const t = Math.min(1, (Date.now() - start) / ms);
      if (t < 1) {
        move(from + (to - from) * (1 - (1 - t) ** 3));
        live.current.frame = requestAnimationFrame(go);
      } else {
        // The new time takes over the front side, and the turn starts from nothing again.
        live.current.rot = 0;
        live.current.side = 0;
        setRot(0);
        const steps = -Math.round(to / FACE);
        if (steps) live.current.onTurn(steps * STEP);
      }
    };
    go();
  };
  // Leaving in the middle of a turn keeps the side it was heading to.
  useEffect(() => () => cancelAnimationFrame(live.current.frame), []);

  const pan = useRef(
    PanResponder.create({
      onStartShouldSetPanResponder: () => true,
      onMoveShouldSetPanResponder: (_, m) => Math.abs(m.dx) > 3,
      onPanResponderGrant: () => cancelAnimationFrame(live.current.frame),
      onPanResponderMove: (_, m) => move(m.dx * TURN_PER_POINT),
      onPanResponderRelease: (e, m) => {
        const still = Math.abs(m.dx) < 5;
        const x = onStage(e.nativeEvent.locationX);
        if (still) settle(x < 100 ? FACE : x > 250 ? -FACE : 0);
        else settle(Math.round(((m.dx + m.vx * 160) * TURN_PER_POINT) / FACE) * FACE);
      },
      onPanResponderTerminate: () => settle(0),
    }),
  ).current;

  const skin = resting ? 'plain' : stone.type;
  const frame = Math.round((((rot % 60) + 60) % 60) / 5) % 12;
  const pictures = (day ? dayTurn : eveTurn)[skin];
  const color = onStone(scene, skin);
  const near = Math.round(-rot / FACE);
  return (
    <View style={{ position: 'absolute', left: 0, top: 0, width: 390, height: 844 }} pointerEvents="box-none">
      <View pointerEvents="none">
        {[2, 1].map((k) => (
          <Image key={k} source={under[scene][k - 1]} fadeDuration={0} style={{ position: 'absolute', left: 195 - g.w / 2, top: g.y - g.h / 2 + g.step * k, width: g.w, height: g.h, transform: [{ scale: 1 + 0.08 * k }] }} />
        ))}
      </View>
      <View style={{ position: 'absolute', left: 195 - g.w / 2, top: g.y - g.h / 2, width: g.w, height: g.h }} pointerEvents="none">
        {pictures.map((p, i) => (
          <Image key={i} source={p} fadeDuration={0} style={{ position: 'absolute', width: g.w, height: g.h, opacity: i === frame ? 1 : 0 }} />
        ))}
        <Svg width={g.w} height={g.h} style={{ position: 'absolute' }}>
          {[-2, -1, 0, 1, 2].map((d) => {
            const j = near + d;
            const angle = -90 + FACE * j + rot;
            const facing = -Math.sin((angle * Math.PI) / 180);
            if (facing < 0.12) return null;
            const size = g.side + (g.front - g.side) * Math.max(0, (facing - 0.5) * 2);
            return (
              <G key={j} transform={`matrix(${sideMatrix(angle, g.a, g.unit, g.el, g.w / 2, g.h / 2).join(' ')})`} opacity={Math.min(1, facing * 2.2)}>
                <SvgText y={size * 0.35} fontSize={size} fontFamily={facing > 0.8 ? LIGHT : LINE} fill={color} textAnchor="middle">{clockTime(stone.at + STEP * j)}</SvgText>
              </G>
            );
          })}
          {day && <Sign type={stone.type} color={color} matrix={[1, 0, 0, 0.67, g.w / 2, g.h / 2 - 32]} size={2.2} />}
        </Svg>
      </View>
      <View
        {...pan.panHandlers}
        accessible
        accessibilityRole="adjustable"
        accessibilityLabel="Time"
        accessibilityValue={{ text: clockTime(stone.at) }}
        accessibilityActions={[{ name: 'increment' }, { name: 'decrement' }]}
        onAccessibilityAction={(e) => onTurn(e.nativeEvent.actionName === 'increment' ? STEP : -STEP)}
        style={{ position: 'absolute', left: 20, width: 350, top: g.y - (day ? 130 : 85), height: 260 }}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  note: { position: 'absolute', left: 30, top: 222, width: 320, height: 44, paddingVertical: 0, paddingHorizontal: 0, fontFamily: LINE, fontSize: 23, borderBottomWidth: 1.4 },
});
