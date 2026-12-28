import { useEffect } from 'react';

import { backs } from '../art.ts';
import { Ring } from '../Ring.tsx';
import { Logo, Stage, Title, useScene, Words } from '../Stage.tsx';
import { words } from '../theme.ts';

export function Saving({ done }: { done: () => void }) {
  const { scene } = useScene();
  useEffect(() => {
    const t = setTimeout(done, 1500);
    return () => clearTimeout(t);
    // Runs once: the screen shows a single stroke and then leaves.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  return (
    <Stage back={scene === 'day' ? backs.floor : backs.blank} shade={false}>
      <Title>Vak</Title>
      <Ring color={words(scene)} top={310} />
      <Words y={560} center>Telling your clocks.</Words>
      <Logo />
    </Stage>
  );
}
