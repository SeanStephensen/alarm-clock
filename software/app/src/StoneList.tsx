import { Image, Pressable, View } from 'react-native';
import Svg, { G, Text as SvgText } from 'react-native-svg';

import { dayLarge, eveLarge, eveLargeBase } from './art.ts';
import { Chosen, sideMatrix, Sign, type Skin } from './marks.tsx';
import { useScene } from './Stage.tsx';
import { LINE, onStone } from './theme.ts';

export interface Item {
  id: string;
  skin: Skin;
  lines: [string, string];
  label?: string;
  /** A resting stone loses its colour but keeps its sign. */
  rests?: boolean;
  chosen?: boolean;
  onPress: () => void;
}

const DAY = { w: 300, h: 280, unit: 213, el: 58, pitch: 96 };
const EVE = { w: 370, h: 170, unit: 300, el: 9, pitch: 109.6 };

/** Stones big enough to read: laid out on the floor by day, stacked on the shelf in the evening. */
export function StoneList({ items }: { items: Item[] }) {
  const { scene } = useScene();
  const n = items.length;
  const day = scene === 'day';
  const g = day ? DAY : EVE;
  const f = day ? Math.min(1, 350 / ((n - 1) * g.pitch || 1)) : Math.min(1, 395 / ((n - 1) * g.pitch + 66));
  const at = (i: number) => (day
    ? { x: n === 1 ? 195 : 195 + (i % 2 ? 84 : -84) * Math.min(1, f * 1.04), y: (n < 3 ? 350 : n > 6 ? 290 : 304) + i * g.pitch * f }
    : { x: 195, y: 640 - (n - 1 - i) * g.pitch * f });
  // By day the nearer stone is drawn last; in the evening the top stone is.
  const order = items.map((_, i) => i);
  if (!day) order.reverse();
  return (
    <View style={{ position: 'absolute', left: 0, top: 0 }}>
      {order.map((i) => {
        const it = items[i];
        const { x, y } = at(i);
        const skin = it.rests ? 'plain' : it.skin;
        const color = onStone(scene, skin);
        const picture = day ? dayLarge[skin] : i === n - 1 ? eveLargeBase[skin] : eveLarge[skin];
        const cy = day ? -18 : 22;
        const longest = Math.max(...it.lines.map((l) => l.length));
        // As big as the side of the stone allows, and not smaller when the stack is.
        const size = Math.min((day ? 20 : 21) / f, (day ? 148 : 162) / (longest * 0.44));
        const squash = day ? 0.92 : 1;
        return (
          <View key={it.id} style={{ position: 'absolute', left: x - g.w / 2, top: y - g.h / 2, width: g.w, height: g.h, transform: [{ scale: f }]}} pointerEvents="box-none">
            <Image source={picture} fadeDuration={0} style={{ width: g.w, height: g.h }} />
            <Svg width={g.w} height={g.h} style={{ position: 'absolute' }} pointerEvents="none">
              <G transform={`translate(${g.w / 2} ${g.h / 2 + cy}) scale(1 ${squash})`}>
                <SvgText y={-size * 0.29} fontSize={size} fontFamily={LINE} fill={color} textAnchor="middle">{it.lines[0]}</SvgText>
                <SvgText y={size * 0.96} fontSize={size} fontFamily={LINE} fill={color} textAnchor="middle">{it.lines[1]}</SvgText>
              </G>
              {it.skin !== 'plain' && (day
                ? <Sign type={it.skin} color={color} matrix={[1, 0, 0, 0.8, g.w / 2, g.h / 2 + 78]} size={1.05} />
                : <Sign type={it.skin} color={color} matrix={sideMatrix(-150, 0.468, g.unit, g.el, g.w / 2, g.h / 2)} size={1.7} />)}
              {it.chosen && <Chosen color={color} matrix={day ? [1, 0, 0, 0.8, g.w / 2, g.h / 2 + 78] : sideMatrix(-150, 0.468, g.unit, g.el, g.w / 2, g.h / 2)} size={day ? 1 : 1.5} />}
            </Svg>
            <Pressable
              accessibilityRole="button"
              accessibilityLabel={it.label ?? it.lines.join(' ')}
              onPress={it.onPress}
              style={day
                ? { position: 'absolute', left: 60, top: 42, width: 180, height: 170 }
                : { position: 'absolute', left: 30, top: 34, width: 310, height: 108 }}
            />
          </View>
        );
      })}
    </View>
  );
}
