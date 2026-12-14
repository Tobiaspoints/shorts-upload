import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, random} from 'remotion';

// "Still Unexplained" style: dark, foggy, film grain, serif headlines, blood-red accents.
const RED = '#C8102E', BONE = '#EDE6DA', DIM = '#8a8178';
const SERIF = 'Charter, Bitstream Charter, DejaVu Serif, serif';
const ease = (f: number, fps: number, delay = 0, damping = 14) => spring({frame: f - delay, fps, config: {damping, mass: 0.7}});

const Atmosphere: React.FC = () => {
  const f = useCurrentFrame();
  const flick = 0.92 + 0.08 * random(`fl${Math.floor(f / 3)}`);
  const gx = Math.round(random(`gx${f}`) * 200), gy = Math.round(random(`gy${f}`) * 200);
  return (
    <AbsoluteFill style={{background: '#09090b', opacity: flick}}>
      {[0, 1, 2].map(i => {
        const x = 540 + Math.sin(f / (90 + i * 40) + i * 2) * 380;
        const y = 500 + i * 520 + Math.cos(f / (110 + i * 30) + i) * 160;
        return <div key={i} style={{position: 'absolute', left: x - 700, top: y - 500, width: 1400, height: 1000, borderRadius: '50%',
          background: 'radial-gradient(closest-side, rgba(120,130,150,0.16), rgba(0,0,0,0))', filter: 'blur(30px)'}} />;
      })}
      <svg width="1280" height="2120" style={{position: 'absolute', left: -gx, top: -gy, opacity: 0.22, mixBlendMode: 'screen'}}>
        <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" stitchTiles="stitch" /><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.5 0" /></filter>
        <rect width="100%" height="100%" filter="url(#g)" />
      </svg>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 35%, rgba(0,0,0,0.85) 100%)'}} />
    </AbsoluteFill>
  );
};

const Kicker: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const n = Math.floor(interpolate(f, [0, 20], [0, text.length], {extrapolateRight: 'clamp'}));
  const cursor = Math.floor(f / 8) % 2 ? '_' : ' ';
  return <div style={{position: 'absolute', top: 160, left: 90, right: 90, fontFamily: 'JetBrains Mono, DejaVu Sans Mono, monospace', fontSize: 34, letterSpacing: 4, color: RED, textTransform: 'uppercase'}}>{text.slice(0, n)}{cursor}</div>;
};

const Headline: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const words = text.split(' ');
  return (
    <div style={{position: 'absolute', top: 230, left: 90, right: 90, fontFamily: SERIF, fontSize: 96, lineHeight: 1.1, color: BONE, textShadow: '0 4px 30px rgba(0,0,0,0.9)'}}>
      {words.map((w, i) => {
        const accent = w.startsWith('*');
        const clean = w.replace(/\*/g, '');
        const o = interpolate(f, [i * 4, i * 4 + 12], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        const b = interpolate(f, [i * 4, i * 4 + 12], [12, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return <span key={i} style={{display: 'inline-block', marginRight: 24, opacity: o, filter: `blur(${b}px)`,
          ...(accent ? {fontStyle: 'italic', color: RED, textShadow: `0 0 30px rgba(200,16,46,0.6)`} : {})}}>{clean}</span>;
      })}
    </div>
  );
};

const Captions: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const words = text.split(/\s+/);
  const weights = words.map(w => w.length + 2); const tot = weights.reduce((a, b) => a + b, 0);
  const speak = (dur - 0.35) * fps; let acc = 0;
  const starts = weights.map(w => { const s = acc / tot * speak; acc += w; return s; });
  let cur = starts.findIndex((s, i) => f >= s && (i === words.length - 1 || f < starts[i + 1])); if (cur < 0) cur = 0;
  const chunk = Math.floor(cur / 3) * 3; const shown = words.slice(chunk, chunk + 3);
  return (
    <div style={{position: 'absolute', bottom: 430, left: 50, right: 50, textAlign: 'center'}}>
      {shown.map((w, i) => {
        const on = chunk + i === cur;
        return <span key={chunk + i} style={{display: 'inline-block', margin: '0 14px', fontFamily: 'Inter', fontWeight: 900, fontSize: 80, textTransform: 'uppercase',
          color: on ? RED : BONE, transform: `scale(${on ? 1.1 : 1})`,
          textShadow: '0 0 6px #000, 0 6px 18px rgba(0,0,0,0.95), 3px 3px 0 #000, -3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000'}}>{w}</span>;
      })}
    </div>
  );
};

const Visual: React.FC<{v: any}> = ({v}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const p = ease(f, fps, 6);
  const wrap: React.CSSProperties = {position: 'absolute', top: 560, left: 0, right: 0, height: 700, display: 'flex', alignItems: 'center', justifyContent: 'center'};
  if (v.type === 'emoji') {
    const sway = Math.sin(f / 25) * 4;
    return <div style={wrap}>
      <div style={{position: 'absolute', width: 620, height: 620, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(200,16,46,0.28), rgba(0,0,0,0))', transform: `scale(${0.9 + Math.sin(f / 12) * 0.06})`}} />
      <div style={{fontSize: 320, opacity: p, transform: `scale(${0.85 + p * 0.15}) rotate(${sway}deg)`, filter: 'grayscale(0.75) contrast(1.2) brightness(0.85) drop-shadow(0 0 40px rgba(0,0,0,0.9))'}}>{v.emoji}</div>
      {(v.side || []).map((e: string, i: number) => { const q = ease(f, fps, 14 + i * 7); const ang = (i / v.side.length) * Math.PI * 2 + f / 90;
        return <div key={i} style={{position: 'absolute', fontSize: 110, left: 540 + Math.cos(ang) * 360 - 55, top: 350 + Math.sin(ang) * 260 - 55, opacity: q * 0.75, filter: 'grayscale(1) brightness(0.8) blur(1px)'}}>{e}</div>; })}
      {v.badge && <div style={{position: 'absolute', bottom: 40, opacity: ease(f, fps, 20), transform: `rotate(-6deg) scale(${1.4 - 0.4 * ease(f, fps, 20, 9)})`, border: `6px solid ${RED}`, color: RED, padding: '10px 36px',
        fontFamily: 'Inter', fontWeight: 900, fontSize: 70, letterSpacing: 6, textTransform: 'uppercase', background: 'rgba(0,0,0,0.4)'}}>{v.badge}</div>}
    </div>;
  }
  if (v.type === 'file') {
    // a case-file card with typed lines and an optional stamp
    const lines: string[] = v.lines || [];
    return <div style={wrap}>
      <div style={{width: 860, padding: '50px 56px', background: '#d9cfbd', color: '#1b1815', transform: `translateY(${(1 - p) * 120}px) rotate(-1.5deg)`, opacity: p,
        boxShadow: '0 40px 80px rgba(0,0,0,0.8)', fontFamily: 'JetBrains Mono, DejaVu Sans Mono, monospace', position: 'relative'}}>
        <div style={{fontSize: 34, letterSpacing: 6, borderBottom: '3px solid #1b1815', paddingBottom: 14, marginBottom: 24}}>{v.title || 'CASE FILE'}</div>
        {lines.map((l, i) => { const st = 14 + i * 14; const n = Math.floor(interpolate(f, [st, st + 16], [0, l.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
          return <div key={i} style={{fontSize: 42, lineHeight: 1.5, whiteSpace: 'pre'}}>{l.slice(0, n)}</div>; })}
        {v.stamp && <div style={{position: 'absolute', right: 30, bottom: 30, transform: `rotate(-12deg) scale(${2 - ease(f, fps, 18 + lines.length * 14, 10)})`, opacity: ease(f, fps, 18 + lines.length * 14),
          border: `7px solid ${RED}`, color: RED, padding: '6px 26px', fontFamily: 'Inter', fontWeight: 900, fontSize: 64, letterSpacing: 4}}>{v.stamp}</div>}
      </div>
    </div>;
  }
  if (v.type === 'stat') {
    return <div style={{...wrap, flexDirection: 'column', gap: 30}}>
      {v.items.map((it: any, i: number) => { const q = ease(f, fps, 8 + i * 12);
        const n = Math.round(interpolate(f, [8 + i * 12, 40 + i * 12], [0, it.value], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        return <div key={i} style={{width: 840, padding: '24px 44px', display: 'flex', alignItems: 'center', gap: 40, opacity: q, transform: `translateX(${(1 - q) * (i % 2 ? 300 : -300)}px)`,
          borderLeft: `8px solid ${it.hot ? RED : BONE}`, background: 'rgba(20,20,24,0.85)', boxShadow: '0 20px 50px rgba(0,0,0,0.7)'}}>
          <div style={{fontSize: 96, filter: 'grayscale(0.6)'}}>{it.emoji}</div>
          <div><div style={{fontFamily: SERIF, fontSize: 110, color: it.hot ? RED : BONE, lineHeight: 1, whiteSpace: 'nowrap'}}>{it.prefix || ''}{n}{it.unit}</div>
          <div style={{fontFamily: 'JetBrains Mono, DejaVu Sans Mono, monospace', fontSize: 36, color: DIM}}>{it.label}</div></div>
        </div>; })}
    </div>;
  }
  if (v.type === 'cta') {
    return <div style={{...wrap, flexDirection: 'column', gap: 50}}>
      <div style={{fontSize: 240, opacity: p, filter: 'grayscale(0.7)'}}>{v.emoji || '🕯️'}</div>
      <div style={{opacity: ease(f, fps, 12), border: `5px solid ${RED}`, color: BONE, fontFamily: 'Inter', fontWeight: 900, fontSize: 80, padding: '26px 80px', letterSpacing: 6,
        boxShadow: `0 0 ${30 + Math.sin(f / 6) * 15}px rgba(200,16,46,0.7)`}}>{v.label || 'FOLLOW'}</div>
    </div>;
  }
  return null;
};

const SceneWrap: React.FC<{len: number; children: React.ReactNode}> = ({len, children}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 8, len - 6, len], [0, 1, 1, 0.2], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const s = interpolate(f, [0, len], [1, 1.05]);
  return <AbsoluteFill style={{opacity: o, transform: `scale(${s})`}}>{children}</AbsoluteFill>;
};

export const DarkShort: React.FC<{spec: any}> = ({spec}) => {
  const {fps} = useVideoConfig();
  let start = 0;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Atmosphere />
      <Audio src={staticFile(`${spec.audioDir}/drone.wav`)} volume={0.35} />
      {spec.scenes.map((sc: any, i: number) => {
        const d = spec.durs[i]; const from = Math.round(start * fps); start += d;
        const len = Math.round(d * fps) + (i === spec.scenes.length - 1 ? 20 : 0);
        return <Sequence key={i} from={from} durationInFrames={len}>
          <SceneWrap len={len}>
            <Kicker text={sc.kicker} />
            <Headline text={sc.headline} />
            <Visual v={sc.visual} />
            <Captions text={sc.vo} dur={d} />
          </SceneWrap>
          <Audio src={staticFile(`${spec.audioDir}/s${i}.wav`)} />
        </Sequence>;
      })}
    </AbsoluteFill>
  );
};
