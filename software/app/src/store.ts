import AsyncStorage from '@react-native-async-storage/async-storage';
import { useCallback, useEffect, useRef, useState } from 'react';

import { firstState, type VakState } from './model.ts';

const KEY = 'vak-state-1';

/** Everything the app knows, kept on the phone. */
export function useVak() {
  const [state, setState] = useState<VakState>();
  const loaded = useRef(false);
  useEffect(() => {
    AsyncStorage.getItem(KEY)
      .then((text) => {
        const saved = text ? (JSON.parse(text) as VakState) : undefined;
        setState(saved?.version === 1 ? saved : firstState());
      })
      .catch(() => setState(firstState()))
      .finally(() => {
        loaded.current = true;
      });
  }, []);
  useEffect(() => {
    if (state && loaded.current) AsyncStorage.setItem(KEY, JSON.stringify(state)).catch(() => {});
  }, [state]);
  const update = useCallback((f: (s: VakState) => VakState) => setState((s) => (s ? f(s) : s)), []);
  return { state, update };
}
