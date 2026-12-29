// Sunrise and sunset for a date and place, from the standard sunrise equation.
// Good to a few minutes, worked out on the phone, so no place leaves it.
const rad = Math.PI / 180;
const wrap = (m: number) => ((m % 1440) + 1440) % 1440;

export function sunTimes(day: Date, lat: number, lon: number): { rise: number; set: number } | 'up' | 'down' {
  const noonUtc = Date.UTC(day.getFullYear(), day.getMonth(), day.getDate(), 12);
  const n = Math.round(noonUtc / 86400000 - 10957.5);
  const mean = n - lon / 360;
  const M = (357.5291 + 0.98560028 * mean) % 360;
  const C = 1.9148 * Math.sin(M * rad) + 0.02 * Math.sin(2 * M * rad) + 0.0003 * Math.sin(3 * M * rad);
  const L = (M + C + 180 + 102.9372) % 360;
  const transit = mean + 0.0053 * Math.sin(M * rad) - 0.0069 * Math.sin(2 * L * rad);
  const dec = Math.asin(Math.sin(L * rad) * Math.sin(23.44 * rad));
  const cosH = (Math.sin(-0.833 * rad) - Math.sin(lat * rad) * Math.sin(dec)) / (Math.cos(lat * rad) * Math.cos(dec));
  if (cosH < -1) return 'up';
  if (cosH > 1) return 'down';
  const half = Math.acos(cosH) / rad / 360;
  // Days since noon on 1 January 2000, turned into local minutes after midnight.
  const local = (d: number) => {
    const at = new Date((d + 10957.5) * 86400000);
    return wrap(Math.round(at.getUTCHours() * 60 + at.getUTCMinutes() - at.getTimezoneOffset()));
  };
  return { rise: local(transit - half), set: local(transit + half) };
}
