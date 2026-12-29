import { createContext, useContext, useEffect, useRef, type ReactNode } from 'react';
import {
  AccessibilityInfo, Animated, Dimensions, Image, Platform, Pressable, StyleSheet, Text, useWindowDimensions, View,
  type ImageSourcePropType, type TextStyle,
} from 'react-native';
import Svg, { Defs, G, LinearGradient, Path, Rect, Stop } from 'react-native-svg';

import { LOGO, LOGO_BOX } from './logo.ts';
import type { Scene } from './model.ts';
import { BRUSH, FLOOR, LINE, NIGHT_SKY, words } from './theme.ts';

// Every screen is laid out on a 390 by 844 stage, scaled to fit the phone.
export const W = 390;
export const H = 844;

export const SceneContext = createContext<{ scene: Scene; night: boolean; flip?: () => void }>({ scene: 'day', night: false });
export const useScene = () => useContext(SceneContext);

/** A touch position in stage units. The phone already gives those; a browser gives screen pixels. */
export function onStage(x: number) {
  if (Platform.OS !== 'web') return x;
  const { width, height } = Dimensions.get('window');
  return x / Math.min(width / W, height / H);
}

export function Stage({ back, children, shade = true }: { back: ImageSourcePropType; children: ReactNode; shade?: boolean }) {
  const { width, height } = useWindowDimensions();
  const { scene, night } = useScene();
  const s = Math.min(width / W, height / H);
  // The background picture is 560 by 1040 around the stage; grow it if a screen needs more.
  const more = Math.max(1, width / s / 560, height / s / 1040);
  const show = useRef(new Animated.Value(0)).current;
  useEffect(() => {
    let live = true;
    AccessibilityInfo.isReduceMotionEnabled().then((still) => {
      if (live) Animated.timing(show, { toValue: 1, duration: still ? 0 : 260, useNativeDriver: true }).start();
    });
    return () => {
      live = false;
    };
  }, [show]);
  return (
    <View style={[styles.fill, { backgroundColor: scene === 'day' ? FLOOR : NIGHT_SKY }]}>
      <View style={{ width: W, height: H, transform: [{ scale: s }] }}>
        <Image source={back} fadeDuration={0} style={[styles.back, { transform: [{ scale: more }] }]} />
        {scene === 'evening' && shade && (
          <Shade />
        )}
        <Animated.View style={[styles.stage, { opacity: show }]}>{children}</Animated.View>
        {night && <View pointerEvents="none" style={styles.night} />}
      </View>
    </View>
  );
}

/** Darkens the foot of an evening screen, so the words there can be read. */
export const Shade = () => (
  <Svg width={560} height={344} style={styles.shade} pointerEvents="none">
    <Defs>
      <LinearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
        <Stop offset="0" stopColor="#14181B" stopOpacity={0} />
        <Stop offset="0.45" stopColor="#14181B" stopOpacity={0.72} />
      </LinearGradient>
    </Defs>
    <Rect width={560} height={344} fill="url(#shade)" />
  </Svg>
);

export function Words({ x = 30, y, size = 25, children, soft, center, width, style }: {
  x?: number; y: number; size?: number; children: ReactNode; soft?: boolean; center?: boolean; width?: number; style?: TextStyle;
}) {
  const { scene } = useScene();
  const line = Math.round(size * 1.36);
  return (
    <Text
      maxFontSizeMultiplier={1.1}
      style={[
        { position: 'absolute', top: y - line * 0.76, fontFamily: LINE, fontSize: size, lineHeight: line, color: words(scene), opacity: soft ? 0.8 : 1 },
        center ? { left: 0, width: W, textAlign: 'center' } : { left: x, width: width ?? W - x - 12 },
        style,
      ]}
    >
      {children}
    </Text>
  );
}

/** The quiet voice at the top of each screen: a fact, then what to do. */
export const Voice = ({ fact, hint }: { fact: string; hint: string }) => (
  <>
    <Words y={148}>{fact}</Words>
    <Words y={182} soft>{hint}</Words>
  </>
);

export function Title({ children, onBack }: { children: string; onBack?: () => void }) {
  const { scene, flip } = useScene();
  return (
    <>
      <Text accessibilityRole="header" maxFontSizeMultiplier={1.1} numberOfLines={1} style={[styles.title, { color: words(scene) }]}>
        {children}
      </Text>
      {onBack && (
        <Pressable accessibilityRole="button" accessibilityLabel="Back" onPress={onBack} style={styles.backButton}>
          <Svg width={48} height={48}>
            <Path d="M26 15L17 24L26 33" fill="none" stroke={words(scene)} strokeWidth={2.2} strokeLinecap="round" strokeLinejoin="round" />
          </Svg>
        </Pressable>
      )}
      {flip && (
        <Pressable accessibilityRole="button" accessibilityLabel={scene === 'day' ? 'Show the evening view' : 'Show the day view'} onPress={flip} style={styles.flip}>
          <Svg width={30} height={30} viewBox="-15 -15 30 30">
            <Path d="M0 -13L11.3 -6.5V6.5L0 13L-11.3 6.5V-6.5Z" fill="none" stroke={words(scene)} strokeWidth={2.2} strokeLinejoin="round" />
            <Path d="M0 -13L11.3 -6.5V6.5L0 13Z" fill={words(scene)} />
          </Svg>
        </Pressable>
      )}
    </>
  );
}

export function Logo() {
  const { scene } = useScene();
  return (
    <View accessible accessibilityLabel="Sen" style={styles.logo}>
      <Svg width={43.8} height={20} viewBox={LOGO_BOX}>
        <G transform="scale(1 -1)">
          <Path d={LOGO} fill={words(scene)} fillRule="evenodd" />
        </G>
      </Svg>
    </View>
  );
}

export function Tap({ x, y, width, onPress, children, center, size = 18, soft }: {
  x: number; y: number; width: number; onPress: () => void; children: string; center?: boolean; size?: number; soft?: boolean;
}) {
  const { scene } = useScene();
  return (
    <Pressable
      accessibilityRole="button"
      onPress={onPress}
      style={({ pressed }) => [styles.tap, { left: x, top: y - 29, width, alignItems: center ? 'center' : 'flex-start', opacity: pressed ? 0.5 : soft ? 0.72 : 1 }]}
    >
      <Text maxFontSizeMultiplier={1.1} numberOfLines={1} style={{ fontFamily: LINE, fontSize: size, color: words(scene) }}>{children}</Text>
    </Pressable>
  );
}

const styles = StyleSheet.create({
  fill: { flex: 1, alignItems: 'center', justifyContent: 'center', overflow: 'hidden' },
  back: { position: 'absolute', left: -85, top: -98, width: 560, height: 1040 },
  shade: { position: 'absolute', left: -85, top: 600 },
  stage: { position: 'absolute', left: 0, top: 0, width: W, height: H },
  night: { position: 'absolute', left: -200, top: -200, width: W + 400, height: H + 400, backgroundColor: '#07090B', opacity: 0.42 },
  title: { position: 'absolute', left: 60, width: W - 120, top: 36, textAlign: 'center', fontFamily: BRUSH, fontSize: 29, lineHeight: 44 },
  backButton: { position: 'absolute', left: 9, top: 35, width: 48, height: 48 },
  flip: { position: 'absolute', right: 14, top: 34, width: 48, height: 48, alignItems: 'center', justifyContent: 'center' },
  logo: { position: 'absolute', left: W / 2 - 21.9, top: 796 },
  tap: { position: 'absolute', height: 46, justifyContent: 'center' },
});
