import { useFonts } from 'expo-font';
import { StatusBar } from 'expo-status-bar';
import { useEffect, useState } from 'react';
import { AppState, View } from 'react-native';

import { sceneAt } from './src/logic.ts';
import type { Route } from './src/Nav.tsx';
import { AddStone, CairnScreen, NewDay } from './src/screens/Cairn.tsx';
import { Cairns } from './src/screens/Cairns.tsx';
import { Room } from './src/screens/Room.tsx';
import { Saving } from './src/screens/Saving.tsx';
import { AddClock, Bed, Clocks, Settings, Update, View_ } from './src/screens/Settings.tsx';
import { StoneScreen } from './src/screens/Stone.tsx';
import { SceneContext } from './src/Stage.tsx';
import { useVak } from './src/store.ts';
import { FLOOR } from './src/theme.ts';

export default function App() {
  const [fonts] = useFonts({
    SenLine: require('./assets/fonts/SenLine-Regular.ttf'),
    SenLineLight: require('./assets/fonts/SenLine-Light.ttf'),
    SenBrush: require('./assets/fonts/SenBrush-Regular.ttf'),
  });
  const { state, update } = useVak();
  const [route, go] = useState<Route>({ name: 'cairns' });
  const now = useNow();
  if (!fonts || !state) return <View style={{ flex: 1, backgroundColor: FLOOR }} />;

  const look = sceneAt(state, now);
  const p = { state, update, go };
  const screen = () => {
    switch (route.name) {
      case 'cairns': return <Cairns {...p} now={now} />;
      case 'cairn': return <CairnScreen {...p} now={now} cairnId={route.cairnId} />;
      case 'addStone': return <AddStone {...p} cairnId={route.cairnId} />;
      case 'newDay': return <NewDay {...p} />;
      case 'stone': return <StoneScreen {...p} now={now} cairnId={route.cairnId} stoneId={route.stoneId} />;
      case 'saving': return <Saving done={() => go(route.next)} />;
      case 'room': return <Room {...p} now={now} />;
      case 'settings': return <Settings {...p} />;
      case 'view': return <View_ {...p} />;
      case 'bed': return <Bed {...p} />;
      case 'clocks': return <Clocks {...p} />;
      case 'addClock': return <AddClock {...p} />;
      case 'update': return <Update {...p} />;
    }
  };
  const byHand = state.settings.view === 'hand';
  const flip = () => update((s) => ({ ...s, settings: { ...s.settings, handScene: look.scene === 'day' ? 'evening' : 'day' } }));
  return (
    <SceneContext.Provider value={{ ...look, flip: byHand ? flip : undefined }}>
      <StatusBar style={look.scene === 'day' ? 'dark' : 'light'} />
      <View key={route.name} style={{ flex: 1 }}>{screen()}</View>
    </SceneContext.Provider>
  );
}

/** The time, kept fresh while the app is open and when it comes back. */
function useNow() {
  const [now, setNow] = useState(() => new Date());
  useEffect(() => {
    const tick = () => setNow(new Date());
    const timer = setInterval(tick, 20000);
    const back = AppState.addEventListener('change', (s) => s === 'active' && tick());
    return () => {
      clearInterval(timer);
      back.remove();
    };
  }, []);
  return now;
}
