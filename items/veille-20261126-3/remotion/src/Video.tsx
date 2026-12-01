import {AbsoluteFill, Audio, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Sequence, Easing} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Fredoka';
import {BEATS, WORDS, Beat, TOTAL as TOTAL_S} from './beats';
const MUSVOL = 0.068;

const {fontFamily} = loadFont();
const IMGS = ['a', 'b', 'c', 'd', 'e'];
const OUT = '#281450';
const fmt = (n: number) => n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
const stroke = (w = 10) => ({WebkitTextStroke: `${w}px ${OUT}`, paintOrder: 'stroke fill' as const, textShadow: `0 10px 0 ${OUT}`});
const big = (size: number, color: string, extra: React.CSSProperties = {}): React.CSSProperties => ({
  fontFamily, fontWeight: 700, fontSize: size, color, textAlign: 'center', lineHeight: 1.02, padding: '0 36px', ...stroke(size > 200 ? 16 : 12), ...extra,
});
// rotation de sons différents (whoosh + pops), jamais le même deux fois de suite
const SFX = ['whoosh_1', 'pop1', 'whoosh_5', 'whoosh_2', 'pop2', 'whoosh_7', 'whoosh_3', 'pop3', 'whoosh_8', 'whoosh_4', 'whoosh_6'];

const KEYS: [number, number][] = [[0, 0.01], [0.2, 0.1], [0.4, 0.27], [0.6, 0.5], [0.8, 0.76], [1, 1]];
const curveY = (x: number) => {
  for (let i = 1; i < KEYS.length; i++) if (x <= KEYS[i][0]) {
    const [x0, y0] = KEYS[i - 1]; const [x1, y1] = KEYS[i]; const u = (x - x0) / (x1 - x0);
    return y0 + (y1 - y0) * (u * u * (3 - 2 * u));
  }
  return KEYS[KEYS.length - 1][1];
};

const Cubes: React.FC<{frame: number; accent: string}> = ({frame, accent}) => (
  <AbsoluteFill style={{overflow: 'hidden'}}>
    {Array.from({length: 14}).map((_, i) => {
      const seed = i * 97; const size = 60 + (seed % 7) * 22; const x = (seed * 53) % 1000;
      const y = 2100 - ((frame * (6 + (seed % 5) * 2.2) + seed * 130) % 2300);
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: 16,
        background: i % 2 ? '#FFD628' : accent, opacity: 0.3, transform: `rotate(${frame * 0.7 + seed}deg)`}} />;
    })}
  </AbsoluteFill>
);

const Mascot: React.FC<{pose: string; corner: boolean; frame: number; fps: number}> = ({pose, corner, frame, fps}) => {
  const enter = spring({frame, fps, config: {damping: 9, stiffness: 140}, durationInFrames: 18});
  const size = corner ? 270 : 480;
  return <div style={{position: 'absolute', top: 70, right: 30, width: size, zIndex: 6}}>
    <Img src={staticFile(`mascotte_${pose}_transparent.png`)} style={{width: '100%', transform: `scale(${enter}) rotate(${Math.sin(frame / 8) * 5}deg)`, filter: 'drop-shadow(0 16px 30px rgba(0,0,0,0.5))'}} />
  </div>;
};

const Caption: React.FC<{t: number; frame: number; fps: number; accent: string}> = ({t, frame, fps, accent}) => {
  let idx = WORDS.findIndex((w) => t >= w.start && t < w.end);
  if (idx === -1) { for (let i = 0; i < WORDS.length; i++) if (WORDS[i].start <= t) idx = i; }
  if (idx === -1) return null;
  const from = Math.max(0, idx - 1); const slice = WORDS.slice(from, Math.min(WORDS.length, idx + 2));
  return <div style={{position: 'absolute', bottom: 130, left: 20, right: 20, display: 'flex', justifyContent: 'center', columnGap: 30, flexWrap: 'wrap', zIndex: 8}}>
    {slice.map((w, i) => {
      const active = from + i === idx;
      const pop = active ? spring({frame: frame - Math.round(w.start * fps), fps, config: {damping: 10}, durationInFrames: 10}) : 1;
      return <span key={from + i} style={{...big(100, active ? accent : '#fff', {padding: '0 10px', opacity: active ? 1 : 0.75}), transform: `scale(${active ? 0.9 + 0.2 * pop : 1})`}}>{w.text}</span>;
    })}
  </div>;
};

const VALS = [12.4, 16.3, 17];
const LABS = ['JANV.', 'ÉTÉ', 'NOV.'];
const Chart: React.FC<{beat: Beat; p: number}> = ({beat, p}) => {
  const reveal = (beat.r0 ?? 0) + ((beat.r1 ?? 3) - (beat.r0 ?? 0)) * p;
  const H = 820;
  return <div style={{width: 1010, borderRadius: 70, border: `10px solid ${beat.accent}`, background: 'rgba(40,20,80,0.78)', padding: '40px 0 40px', display: 'flex', flexDirection: 'column', alignItems: 'center', boxShadow: `0 0 90px ${beat.accent}88`}}>
    <div style={{display: 'flex', alignItems: 'flex-end', justifyContent: 'space-around', width: 940, height: H + 130}}>
      {VALS.map((v, i) => {
        const g = Math.max(0, Math.min(1, reveal - i));
        const h = (v / 17) * H * g;
        return <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: 'center', width: 290}}>
          <div style={big(100, '#fff', {padding: 0, whiteSpace: 'nowrap', opacity: g > 0.05 ? 1 : 0})}>{(i === 2 ? '17+' : String(v).replace('.', ','))}</div>
          <div style={{width: 250, height: h, borderRadius: 30, background: i === 2 ? '#FFD628' : i === 1 ? '#FF5FA2' : '#5ECBFF', border: `10px solid ${OUT}`, marginTop: 14, boxShadow: `0 0 50px ${beat.accent}`}} />
        </div>;
      })}
    </div>
    <div style={{display: 'flex', justifyContent: 'space-around', width: 940, marginTop: 14}}>
      {LABS.map((l) => <span key={l} style={big(70, '#fff', {padding: 0, width: 290})}>{l}</span>)}
    </div>
    <div style={big(120, beat.accent, {marginTop: 16})}>{beat.label}</div>
  </div>;
};


const Race: React.FC<{beat: Beat; p: number}> = ({beat, p}) => {
  const w = (beat.r0 ?? 0) + ((beat.r1 ?? 1) - (beat.r0 ?? 0)) * p; const rows = beat.rows ?? [];
  const W = 900;
  return <div style={{width: 1010, borderRadius: 70, border: `10px solid ${beat.accent}`, background: 'rgba(40,20,80,0.78)', padding: '50px 0', minHeight: 1020, justifyContent: 'center', display: 'flex', flexDirection: 'column', alignItems: 'center', boxShadow: `0 0 90px ${beat.accent}88`}}>
    {rows.map(([name, val, col], i) => {
      const cur = Math.min(val, w * 82); const len = Math.max(30, (cur / 82) * W); const done = cur >= val;
      return <div key={i} style={{width: 940, marginBottom: rows.length > 2 ? 40 : 70}}>
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end'}}>
          <span style={big(rows.length > 2 ? 100 : 130, '#fff', {padding: 0, whiteSpace: 'nowrap'})}>{name}</span>
          <span style={big(rows.length > 2 ? 170 : 230, done ? col : '#fff', {padding: 0, whiteSpace: 'nowrap'})}>{Math.round(cur)}<span style={{fontSize: 70}}> SEM.</span></span>
        </div>
        <div style={{width: W, height: rows.length > 2 ? 150 : 260, borderRadius: 40, background: '#ffffff22', marginTop: 8, position: 'relative'}}>
          <div style={{width: len, height: '100%', borderRadius: 40, background: col, border: `10px solid ${OUT}`, boxShadow: `0 0 50px ${col}`}} />
          {done && <div style={{position: 'absolute', left: len - 20, top: -40, fontSize: 130}}>🏁</div>}
        </div>
      </div>;
    })}
    <div style={big(110, beat.accent, {marginTop: 0})}>{beat.label}</div>
  </div>;
};

const Remote: React.FC<{frame: number; accent: string; scale?: number}> = ({frame, accent, scale = 1}) => {
  const rot = Math.sin(frame / 3.2) * 26; const dx = Math.sin(frame / 3.2) * 90;
  return <div style={{position: 'relative', width: 700, height: 900, transform: `scale(${scale})`}}>
    {[0, 1, 2].map((k) => <div key={k} style={{position: 'absolute', left: 350 + (k - 1) * 150, top: 40 + k * 8, width: 220, height: 220, borderRadius: '50%', border: `18px solid ${accent}`, opacity: 0.35 - k * 0.08, transform: `scale(${1 + ((frame / 20 + k * 0.3) % 1)})`}} />)}
    <div style={{position: 'absolute', left: 190, top: 20, width: 320, height: 860, borderRadius: 150, background: '#fff', border: `16px solid ${OUT}`,
      transform: `translateX(${dx}px) rotate(${rot}deg)`, boxShadow: `0 0 80px ${accent}`, display: 'flex', flexDirection: 'column', alignItems: 'center', paddingTop: 90}}>
      <div style={{width: 150, height: 150, borderRadius: '50%', background: accent, border: `12px solid ${OUT}`}} />
      <div style={{display: 'flex', gap: 24, marginTop: 50}}>{[0, 1].map((k) => <div key={k} style={{width: 70, height: 70, borderRadius: '50%', background: '#ddd', border: `8px solid ${OUT}`}} />)}</div>
      <div style={{width: 200, height: 60, borderRadius: 30, background: '#5ECBFF', border: `8px solid ${OUT}`, marginTop: 60}} />
      <div style={{width: 200, height: 60, borderRadius: 30, background: '#FFD628', border: `8px solid ${OUT}`, marginTop: 30}} />
    </div>
  </div>;
};

const Compass: React.FC<{frame: number; accent: string}> = ({frame, accent}) => {
  const rot = Math.sin(frame / 6) * 60 + frame * 3;
  return <div style={{position: 'relative', width: 760, height: 760}}>
    {[0, 1, 2].map((k) => <div key={k} style={{position: 'absolute', left: 80, top: 80, width: 600, height: 600, borderRadius: '50%', border: `16px solid ${accent}`, opacity: 0.4 - k * 0.1, transform: `scale(${1 + ((frame / 25 + k * 0.33) % 1) * 0.4})`}} />)}
    <div style={{position: 'absolute', left: 80, top: 80, width: 600, height: 600, borderRadius: '50%', background: '#fff', border: `20px solid ${OUT}`, boxShadow: `0 0 90px ${accent}`}}>
      {['N', 'E', 'S', 'O'].map((l, i) => <span key={l} style={{...big(80, OUT, {padding: 0, WebkitTextStroke: '0px', textShadow: 'none'}), position: 'absolute', left: i % 2 ? (i === 1 ? 480 : 20) : 270, top: i % 2 ? 235 : (i === 0 ? 14 : 460), width: 80}}>{l}</span>)}
      <div style={{position: 'absolute', left: 260, top: 60, width: 60, height: 440, transform: `rotate(${rot}deg)`, transformOrigin: '30px 220px'}}>
        <div style={{width: 0, height: 0, borderLeft: '30px solid transparent', borderRight: '30px solid transparent', borderBottom: `220px solid ${accent}`}} />
        <div style={{width: 0, height: 0, borderLeft: '30px solid transparent', borderRight: '30px solid transparent', borderTop: `220px solid ${OUT}`}} />
      </div>
    </div>
  </div>;
};

const Frise: React.FC<{beat: Beat; p: number; frame: number}> = ({beat, p, frame}) => {
  const reveal = (beat.r0 ?? 0) + ((beat.r1 ?? 1) - (beat.r0 ?? 0)) * p; const W = 880;
  const year = Math.round(1986 + 40 * reveal);
  return <div style={{width: 1010, borderRadius: 70, border: `10px solid ${beat.accent}`, background: 'rgba(40,20,80,0.78)', padding: '110px 0', display: 'flex', flexDirection: 'column', alignItems: 'center', boxShadow: `0 0 90px ${beat.accent}88`}}>
    <div style={big(400, '#fff', {textShadow: `0 0 50px ${beat.accent}, 0 10px 0 ${OUT}`, whiteSpace: 'nowrap', padding: 0})}>{year}</div>
    <div style={{position: 'relative', width: W, height: 330, marginTop: 70}}>
      <div style={{position: 'absolute', left: 0, top: 230, width: W, height: 26, borderRadius: 13, background: '#ffffff33'}} />
      <div style={{position: 'absolute', left: 0, top: 230, width: W * reveal, height: 26, borderRadius: 13, background: beat.accent}} />
      {[1986, 2006, 2026].map((y, i) => <div key={y} style={{position: 'absolute', left: i * W / 2 - 14, top: 214, width: 28, height: 58, borderRadius: 10, background: '#fff', border: `6px solid ${OUT}`}}>
        <span style={{...big(56, '#fff', {padding: 0}), position: 'absolute', top: 70, left: -34, WebkitTextStroke: '5px ' + OUT}}>{y}</span></div>)}
      <div style={{position: 'absolute', left: W * reveal - 55, top: 0, transform: `rotate(${Math.sin(frame / 3) * 20}deg)`}}>
        <div style={{width: 150, height: 150, marginLeft: -20, marginTop: 70, borderRadius: 30, background: '#FFD628', border: `10px solid ${OUT}`, boxShadow: `0 0 40px ${beat.accent}`}}>
          <div style={{width: 30, height: 30, borderRadius: '50%', background: '#5ECBFF', border: `5px solid ${OUT}`, margin: '40px auto 0 40px'}} /></div>
      </div>
    </div>
    <div style={big(170, beat.accent, {marginTop: 70})}>{beat.label}</div>
  </div>;
};

const Stage: React.FC<{beat: Beat; localT: number; dur: number; frame: number; fps: number}> = ({beat, localT, dur, frame, fps}) => {
  const enter = 0.55 + 0.45 * spring({frame, fps, config: {damping: 9, stiffness: 130}, durationInFrames: 16});
  const slow = 1 + 0.07 * Math.min(1, localT / dur);
  const sc = enter * slow;
  const p = Easing.out(Easing.cubic)(Math.min(1, localT / Math.max(0.5, dur * 0.85)));
  if (beat.kind === 'race') return <div style={{transform: `scale(${sc})`}}><Race beat={beat} p={Math.min(1, localT / Math.max(0.5, dur * 0.92))} /></div>;
  if (beat.kind === 'chart') return <div style={{transform: `scale(${sc})`}}><Chart beat={beat} p={Math.min(1, localT / Math.max(0.5, dur * 0.92))} /></div>;
  if (beat.kind === 'frise') return <div style={{transform: `scale(${sc})`}}><Frise beat={beat} p={Math.min(1, localT / Math.max(0.5, dur * 0.9))} frame={frame} /></div>;
  if (beat.kind === 'compass') return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${sc})`, marginTop: -40}}>
    <Compass frame={frame} accent={beat.accent} />
    <div style={big(beat.label.length > 12 ? 150 : 220, beat.accent, {marginTop: -10, maxWidth: 1040})}>{beat.label}</div>
  </div>;
  if (beat.kind === 'remote') return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${sc})`, marginTop: -40}}>
    <Remote frame={frame} accent={beat.accent} />
    <div style={big(beat.label.length > 12 ? 150 : 220, beat.accent, {marginTop: -10, maxWidth: 1040})}>{beat.label}</div>
  </div>;
  if (beat.kind === 'counter') {
    const dec = beat.dec ?? 0; const v = (beat.v0 ?? 0) + ((beat.to ?? 0) - (beat.v0 ?? 0)) * p;
    const txt = dec ? (v / Math.pow(10, dec)).toFixed(dec).replace('.', ',') : beat.nofmt ? String(Math.round(v)) : fmt(Math.round(v));
    const size0 = (beat.to ?? 0) > 100000 ? 230 : beat.dec ? 230 : (beat.to ?? 0) < 1000 ? (beat.suffix ? 360 : 460) : 340;
    const fullTxt = (beat.prefix ?? '') + txt + (beat.suffix ?? '');
    const size = Math.min(size0, Math.floor(900 / (fullTxt.length * 0.6)));
    return <div style={{width: 1000, height: 1250, borderRadius: 80, border: `10px solid ${beat.accent}`, background: 'rgba(40,20,80,0.72)', display: 'flex', flexDirection: 'column',
      alignItems: 'center', justifyContent: 'center', transform: `scale(${sc})`, boxShadow: `0 0 100px ${beat.accent}99`}}>
      <div style={big(size, '#fff', {textShadow: `0 0 50px ${beat.accent}, 0 10px 0 ${OUT}`, whiteSpace: 'nowrap', padding: 0})}>{beat.prefix ?? ''}{txt}{beat.suffix ?? ''}</div>
      <div style={{width: 760, height: 46, borderRadius: 23, background: '#ffffff33', marginTop: 50, overflow: 'hidden'}}>
        <div style={{width: `${p * 100}%`, height: '100%', background: beat.accent}} />
      </div>
      <div style={big(beat.label.length > 14 ? 100 : 130, beat.accent, {marginTop: 36})}>{beat.label}</div>
    </div>;
  }
  if (beat.kind === 'cta') {
    return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${sc})`, marginTop: 300}}>
      <div style={big(160, beat.accent)}>ABONNE-TOI</div>
      <div style={big(135, '#fff', {marginTop: 10})}>À PIXEL FACTS !</div>
      <div style={big(100, '#5ECBFF', {marginTop: 20})}>PROCHAIN FAIT 👇</div>
    </div>;
  }
  const L = beat.label.length;
  return <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `scale(${sc})`}}>
    <div style={{fontSize: 560, lineHeight: 1, transform: `translateY(${Math.sin(frame / 7) * 18}px) rotate(${Math.sin(frame / 11) * 5}deg)`, filter: 'drop-shadow(0 24px 40px rgba(0,0,0,.55))'}}>{beat.icon}</div>
    {beat.sub && <div style={big(100, '#fff', {marginTop: 10})}>{beat.sub}</div>}
    <div style={big(L > 15 ? 125 : L > 9 ? 150 : 200, beat.accent, {marginTop: 10, maxWidth: 1040})}>{beat.label}</div>
  </div>;
};

export const Video: React.FC = () => {
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  // aucun intervalle ne correspond : garder le plan précédent (dernier dont start <= t), jamais le dernier du tableau
  let idx = BEATS.findIndex((b) => t >= b.start && t < b.end);
  if (idx === -1) { idx = 0; for (let i = 0; i < BEATS.length; i++) if (BEATS[i].start <= t) idx = i; }
  const beat = BEATS[idx];
  const dur = beat.end - beat.start; const localT = Math.max(0, t - beat.start); const bf = Math.max(0, frame - Math.round(beat.start * fps));
  const bgZoom = 1.16 + 0.2 * Math.min(1, localT / dur);
  const pan = (idx % 2 ? -1 : 1) * 30 * Math.min(1, localT / dur);
  const isLast = idx === BEATS.length - 1;
  return (
    <AbsoluteFill style={{background: OUT}}>
      <Img src={staticFile('fond_banniere.png')} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover'}} />
      <Img src={staticFile(`img/${IMGS[beat.bg % IMGS.length]}.jpg`)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${bgZoom}) translateX(${pan}px) translateY(-45px)`, opacity: 0.85, filter: 'saturate(1.15)'}} />
      <AbsoluteFill style={{background: `linear-gradient(180deg, ${OUT}00 25%, ${OUT}99 100%)`}} />
      <Cubes frame={frame} accent={beat.accent} />
      <Audio src={staticFile('voix.mp3')} />
      <Audio src={staticFile('musique_brut.mp3')} volume={(f) => MUSVOL * Math.min(1, f / 30) * Math.min(1, (Math.ceil(TOTAL_S * 30) - f) / 45)} />
      {BEATS.map((b, i) => {
        const s = SFX[i % SFX.length];
        return <Sequence key={`w${i}`} from={Math.round(b.start * fps)} durationInFrames={30}>
          <Audio src={staticFile(`${s}.mp3`)} volume={s.startsWith('pop') ? 0.35 : 0.28} />
        </Sequence>;
      })}
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', paddingBottom: 140}}>
        <Stage beat={beat} localT={localT} dur={dur} frame={bf} fps={fps} />
      </AbsoluteFill>
      {beat.mascot && <Mascot pose={beat.mascot} corner={Boolean(beat.corner)} frame={bf} fps={fps} />}
      <Caption t={t} frame={frame} fps={fps} accent={beat.accent} />
      {isLast && <AbsoluteFill style={{background: '#fff', opacity: interpolate(localT, [0, 0.15, 0.4], [0.5, 0.3, 0], {extrapolateRight: 'clamp'}), pointerEvents: 'none'}} />}
    </AbsoluteFill>
  );
};

