import { backs } from '../art.ts';
import { addStone, addCairn, cairnFact, dayName, freeDays, hasBedSensor, inOrder, offered, rests, stoneLines, upcoming } from '../logic.ts';
import { DAYS, MAX_STONES, TYPE_INFO, type VakState } from '../model.ts';
import type { Go } from '../Nav.tsx';
import { Logo, Stage, Tap, Title, useScene, Voice } from '../Stage.tsx';
import { StoneList } from '../StoneList.tsx';

type Update = (f: (s: VakState) => VakState) => void;

const useBack = () => (useScene().scene === 'day' ? backs.floor : backs.shelfbig);

export function CairnScreen({ state, now, cairnId, go }: { state: VakState; now: Date; cairnId: string; go: Go }) {
  const back = useBack();
  const up = upcoming(state.cairns, now).find((u) => u.cairn.id === cairnId);
  if (!up) return null;
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'cairns' })}>{dayName(up)}</Title>
      <Voice fact={cairnFact(up.cairn)} hint="Tap one to change it." />
      <StoneList
        items={inOrder(up.cairn.stones).map((s) => ({
          id: s.id,
          skin: s.type,
          lines: stoneLines(state, s, rests(s, up.date)),
          rests: rests(s, up.date) || (s.type === 'tide' && !hasBedSensor(state)),
          onPress: () => go({ name: 'stone', cairnId, stoneId: s.id }),
        }))}
      />
      {up.cairn.stones.length < MAX_STONES && (
        <Tap x={95} y={764} width={200} center onPress={() => go({ name: 'addStone', cairnId })}>Add a stone</Tap>
      )}
      <Logo />
    </Stage>
  );
}

export function AddStone({ state, cairnId, update, go }: { state: VakState; cairnId: string; update: Update; go: Go }) {
  const back = useBack();
  const cairn = state.cairns.find((c) => c.id === cairnId);
  if (!cairn) return null;
  const types = offered(state, cairn);
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'cairn', cairnId })}>A new stone</Title>
      <Voice fact={`${types.length === 7 ? 'Seven' : 'Six'} kinds of stone.`} hint="Tap the one you want." />
      <StoneList
        items={types.map((type) => ({
          id: type,
          skin: type,
          lines: TYPE_INFO[type].does,
          label: `${TYPE_INFO[type].name}. ${TYPE_INFO[type].does.join(' ')}`,
          onPress: () => {
            const [next, stoneId] = addStone(state, cairnId, type);
            update(() => next);
            go({ name: 'stone', cairnId, stoneId });
          },
        }))}
      />
      <Logo />
    </Stage>
  );
}

export function NewDay({ state, update, go }: { state: VakState; update: Update; go: Go }) {
  const back = useBack();
  return (
    <Stage back={back}>
      <Title onBack={() => go({ name: 'cairns' })}>A new cairn</Title>
      <Voice fact="It comes back every week." hint="Tap the day it belongs to." />
      <StoneList
        items={freeDays(state).slice(0, 6).map((d) => ({
          id: String(d),
          skin: 'plain',
          lines: ['Every', `${DAYS[d]}.`],
          onPress: () => {
            const [next, cairnId] = addCairn(state, d);
            update(() => next);
            go({ name: 'cairn', cairnId });
          },
        }))}
      />
      <Logo />
    </Stage>
  );
}
