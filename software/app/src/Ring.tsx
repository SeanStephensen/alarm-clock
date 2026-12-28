import { useEffect, useState } from 'react';
import Svg, { Path } from 'react-native-svg';

// A hexagon drawn in one brush stroke: full at the start, thinning as it goes.
function points(R: number) {
  const V = [...Array(6)].map((_, k) => {
    const a = ((60 * k - 90) * Math.PI) / 180;
    return [Math.cos(a) * R, Math.sin(a) * R];
  });
  const out: number[][] = [];
  const q = 0.2;
  for (let k = 0; k < 6; k++) {
    const [a, b, c] = [V[k], V[(k + 1) % 6], V[(k + 2) % 6]];
    for (let t = q; t < 1 - q; t += 0.04) out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]);
    const p = [a[0] + (b[0] - a[0]) * (1 - q), a[1] + (b[1] - a[1]) * (1 - q)];
    const r = [b[0] + (c[0] - b[0]) * q, b[1] + (c[1] - b[1]) * q];
    for (let t = 0; t < 1; t += 0.12) {
      out.push([0, 1].map((i) => (1 - t) ** 2 * p[i] + 2 * t * (1 - t) * b[i] + t * t * r[i]));
    }
  }
  return out;
}

const R = 74;
const PEN = 13;
const P = points(R);

function stroke(part: number) {
  const n = Math.max(3, Math.floor(P.length * Math.min(part, 0.965)));
  const left: string[] = [];
  const right: string[] = [];
  for (let i = 0; i < n; i++) {
    const p = P[Math.max(0, i - 1)];
    const q = P[(i + 1) % P.length];
    const l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1;
    const h = (PEN / 2) * (1.12 - 0.62 * (i / P.length)) * Math.min(1, 0.55 + i / 7) * Math.min(1, 0.25 + (n - i) / 7);
    const nx = (-(q[1] - p[1]) / l) * h;
    const ny = ((q[0] - p[0]) / l) * h;
    left.push(`${(P[i][0] + nx).toFixed(1)} ${(P[i][1] + ny).toFixed(1)}`);
    right.unshift(`${(P[i][0] - nx).toFixed(1)} ${(P[i][1] - ny).toFixed(1)}`);
  }
  return `M${left.concat(right).join('L')}Z`;
}

/** Draws itself once in `ms`, or over and over when `loop` is set. */
export function Ring({ color, ms = 1200, loop, top }: { color: string; ms?: number; loop?: boolean; top: number }) {
  const [part, setPart] = useState(0.04);
  useEffect(() => {
    const from = Date.now();
    let frame = requestAnimationFrame(function draw() {
      const t = (Date.now() - from) / ms;
      const u = loop ? t % 1.15 : Math.min(1, t);
      setPart(Math.min(1, 1 - (1 - Math.min(1, u)) ** 2));
      if (loop || t < 1) frame = requestAnimationFrame(draw);
    });
    return () => cancelAnimationFrame(frame);
  }, [loop, ms]);
  return (
    <Svg width={180} height={180} viewBox="-90 -90 180 180" style={{ position: 'absolute', left: 105, top }}>
      <Path d={stroke(part)} fill={color} />
    </Svg>
  );
}
