import { Logo, Tap } from './Stage.tsx';

export type Route =
  | { name: 'cairns' } | { name: 'room' } | { name: 'settings' } | { name: 'newDay' }
  | { name: 'cairn'; cairnId: string } | { name: 'addStone'; cairnId: string }
  | { name: 'stone'; cairnId: string; stoneId: string }
  | { name: 'saving'; next: Route }
  | { name: 'view' } | { name: 'clocks' } | { name: 'bed' } | { name: 'addClock' } | { name: 'update' };
export type Go = (r: Route) => void;

export function Nav({ here, go }: { here: 'cairns' | 'room' | 'settings'; go: Go }) {
  return (
    <>
      <Tap x={30} y={758} width={110} center soft={here !== 'cairns'} onPress={() => go({ name: 'cairns' })}>Cairns</Tap>
      <Tap x={140} y={758} width={110} center soft={here !== 'room'} onPress={() => go({ name: 'room' })}>Room</Tap>
      <Tap x={250} y={758} width={110} center soft={here !== 'settings'} onPress={() => go({ name: 'settings' })}>Settings</Tap>
      <Logo />
    </>
  );
}
