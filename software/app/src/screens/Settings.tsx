import * as Location from 'expo-location';
import { useEffect, useState } from 'react';
import { StyleSheet, TextInput, View } from 'react-native';
import Svg, { ClipPath, Defs, G, Path, Rect } from 'react-native-svg';

import { backs } from '../art.ts';
import { LOGO, LOGO_BOX, STROKE, STROKE_FROM, STROKE_TO } from '../logo.ts';
import { hasBedSensor, setBedSensor } from '../logic.ts';
import type { VakState, ViewRule } from '../model.ts';
import { Nav, type Go } from '../Nav.tsx';
import { Ring } from '../Ring.tsx';
import { Logo, Stage, Tap, Title, useScene, Voice, Words } from '../Stage.tsx';
import { StoneList } from '../StoneList.tsx';
import { LINE, words } from '../theme.ts';

type Props = { state: VakState; update: (f: (s: VakState) => VakState) => void; go: Go };
const useBack = () => (useScene().scene === 'day' ? backs.floor : backs.shelfbig);

const FOLLOWS: Record<ViewRule, [string, string]> = {
  clocks: ['With my wake-up', 'and bedtime.'],
  sun: ['With the sun,', 'where I am.'],
  hand: ['When I change it', 'by hand.'],
};

export function Settings({ state, go }: Props) {
  const back = useBack();
  const n = state.clocks.length;
  return (
    <Stage back={back}>
      <Title>Vak</Title>
      <Voice fact="Four things to set." hint="Tap one to open it." />
      <StoneList
        items={[
          { id: 'view', skin: 'plain', lines: ['Day and', 'evening view.'], onPress: () => go({ name: 'view' }) },
          { id: 'clocks', skin: 'plain', lines: ['Your clocks:', `${['none', 'one', 'two', 'three', 'four'][n] ?? n}.`], onPress: () => go({ name: 'clocks' }) },
          { id: 'bed', skin: 'plain', lines: ['Bed sensor:', hasBedSensor(state) ? 'for practice.' : 'none.'], onPress: () => go({ name: 'bed' }) },
          { id: 'update', skin: 'plain', lines: ['Try a', 'clock update.'], onPress: () => go({ name: 'update' }) },
        ]}
      />
      <Nav here="settings" go={go} />
    </Stage>
  );
}

export function View_({ state, update, go }: Props) {
  const back = useBack();
  const [trouble, setTrouble] = useState(false);
  const { scene } = useScene();
  const now = state.settings.view;
  const pick = async (view: ViewRule) => {
    setTrouble(false);
    let place = state.settings.place;
    if (view === 'sun') {
      try {
        const ask = await Location.requestForegroundPermissionsAsync();
        if (ask.status !== 'granted') throw new Error('no place');
        const at = (await Location.getLastKnownPositionAsync()) ?? (await Location.getCurrentPositionAsync({ accuracy: Location.Accuracy.Lowest }));
        // A tenth of a degree is plenty for the sun, and says less about where you are.
        place = { lat: Math.round(at.coords.latitude * 10) / 10, lon: Math.round(at.coords.longitude * 10) / 10 };
      } catch {
        setTrouble(true);
        return;
      }
    }
    update((s) => ({ ...s, settings: { ...s.settings, view, place, handScene: scene } }));
  };
  const fact = { clocks: 'It follows your clocks.', sun: 'It follows the sun.', hand: 'You change it by hand.' }[now];
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'settings' })}>Day and evening</Title>
      <Voice
        fact={trouble ? 'The phone kept its place private.' : fact}
        hint={trouble ? 'Pick another, or allow it.' : now === 'hand' ? 'Use the sign at the top right.' : 'Tap a stone to change that.'}
      />
      <StoneList
        items={(['clocks', 'sun', 'hand'] as const).map((v) => ({
          id: v,
          skin: 'plain',
          lines: FOLLOWS[v],
          label: `${FOLLOWS[v].join(' ')}${v === now ? ' Chosen.' : ''}`,
          chosen: v === now,
          onPress: () => pick(v),
        }))}
      />
      <Logo />
    </Stage>
  );
}

/** The bed sensor is optional, and none is connected yet: the practice one unlocks the tide stone. */
export function Bed({ state, update, go }: Props) {
  const back = useBack();
  const on = hasBedSensor(state);
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'settings' })}>Bed sensor</Title>
      <Voice fact={on ? 'The tide stone is ready.' : 'You don\u2019t need one.'} hint={on ? 'Add it to any cairn.' : 'For when you lie back down.'} />
      <StoneList
        items={[
          { id: 'none', skin: 'plain', lines: ['I have', 'no sensor.'], chosen: !on, onPress: () => update((s) => setBedSensor(s, false)) },
          { id: 'practice', skin: 'plain', lines: ['Let me try it', 'without one.'], chosen: on, onPress: () => update((s) => setBedSensor(s, true)) },
        ]}
      />
      <Logo />
    </Stage>
  );
}

export function Clocks({ state, go }: Props) {
  const back = useBack();
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'settings' })}>Your clocks</Title>
      <Voice fact="These are for practice." hint="Yours will take their place." />
      <StoneList items={state.clocks.slice(0, 5).map((c) => ({ id: c.id, skin: 'plain', lines: ['The', `${c.room.toLowerCase()} clock.`], onPress: () => {} }))} />
      <Tap x={95} y={764} width={200} center onPress={() => go({ name: 'addClock' })}>Add a clock</Tap>
      <Logo />
    </Stage>
  );
}

/** The step where a clock joins this phone's group. No clock can answer yet. */
export function AddClock({ go }: Props) {
  const { scene } = useScene();
  const [code, setCode] = useState('');
  const [looking, setLooking] = useState(false);
  const [missed, setMissed] = useState(false);
  useEffect(() => {
    if (code.length < 6) return;
    setLooking(true);
    const t = setTimeout(() => {
      setLooking(false);
      setMissed(true);
      setCode('');
    }, 2200);
    return () => clearTimeout(t);
  }, [code]);
  return (
    <Stage back={scene === 'day' ? backs.floor : backs.blank} shade={false}>
      <Title onBack={() => go({ name: 'clocks' })}>Add a clock</Title>
      <Voice
        fact={looking ? 'Looking for your clock.' : missed ? 'No clock answered.' : 'Your clock shows a code.'}
        hint={looking ? 'Stay close to it.' : missed ? 'The first one is still being built.' : 'Type it here.'}
      />
      {looking ? <Ring color={words(scene)} top={310} loop /> : (
        <TextInput
          value={code}
          onChangeText={(t) => setCode(t.replace(/\D/g, '').slice(0, 6))}
          keyboardType="number-pad"
          accessibilityLabel="Code from the clock"
          placeholder="000000"
          placeholderTextColor={scene === 'day' ? '#8D8A81' : '#8B9298'}
          style={[styles.code, { color: words(scene), borderBottomColor: words(scene) }]}
        />
      )}
      <Logo />
    </Stage>
  );
}

const SECONDS = 24;

/** A practice run of a clock update, so the waiting can be judged before there is a clock. */
export function Update({ go }: Props) {
  const { scene } = useScene();
  const [part, setPart] = useState(0);
  useEffect(() => {
    const from = Date.now();
    const t = setInterval(() => setPart(Math.min(1, (Date.now() - from) / (SECONDS * 1000))), 120);
    return () => clearInterval(t);
  }, []);
  const done = part >= 1;
  const left = Math.ceil(((1 - part) * SECONDS) / 5) * 5;
  const c = words(scene);
  return (
    <Stage back={scene === 'day' ? backs.floor : backs.blank} shade={false}>
      <Title onBack={() => go({ name: 'settings' })}>Update</Title>
      <Voice fact={done ? 'Your clock is up to date.' : 'Your clock is learning.'} hint="This is only a practice run." />
      {!done && <Ring color={c} top={250} loop ms={2400} />}
      <View accessible accessibilityLabel={`${Math.round(part * 100)} percent`} style={{ position: 'absolute', left: 95, top: 480 }}>
        <Svg width={200} height={91} viewBox={LOGO_BOX}>
          <Defs>
            <ClipPath id="done">
              <Rect x={STROKE_FROM} y={-760} width={(STROKE_TO - STROKE_FROM) * part} height={300} />
            </ClipPath>
            <ClipPath id="letters">
              <Rect x={-40} y={-560} width={1760} height={620} />
              <Rect x={-40} y={-760} width={STROKE_FROM + 38} height={820} />
            </ClipPath>
          </Defs>
          <G clipPath="url(#letters)"><Path d={LOGO} fill={c} fillRule="evenodd" transform="scale(1 -1)" /></G>
          <Path d={STROKE} fill={c} opacity={0.25} transform="scale(1 -1)" />
          <G clipPath="url(#done)"><Path d={STROKE} fill={c} transform="scale(1 -1)" /></G>
        </Svg>
      </View>
      <Words y={640} center>{`${Math.round(part * 100)}%`}</Words>
      <Words y={674} center soft>{done ? 'All done.' : `About ${left} seconds left.`}</Words>
    </Stage>
  );
}

const styles = StyleSheet.create({
  code: { position: 'absolute', left: 75, top: 330, width: 240, height: 64, textAlign: 'center', fontFamily: LINE, fontSize: 40, letterSpacing: 6, borderBottomWidth: 1.6 },
});
