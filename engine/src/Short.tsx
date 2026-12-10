import React from 'react';
import {Character} from './Character';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';

const RED = '#E0533D', INK = '#1d1b19';
const ease = (f: number, fps: number, delay = 0, damping = 12) => spring({frame: f - delay, fps, config: {damping, mass: 0.6}});

const Paper: React.FC<{tone: string}> = ({tone}) => (
  <AbsoluteFill style={{background: tone}}>
    <svg width="1080" height="1920" style={{position: 'absolute', opacity: 0.35}}>
      <filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" stitchTiles="stitch" /><feColorMatrix values="0 0 0 0 0.3  0 0 0 0 0.25  0 0 0 0 0.2  0 0 0 0.35 0" /></filter>
      <rect width="100%" height="100%" filter="url(#n)" />
    </svg>
    <svg width="1080" height="1920" style={{position: 'absolute', opacity: 0.07}}>
      <defs><pattern id="g" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke={INK} strokeWidth="2" /></pattern></defs>
      <rect width="100%" height="100%" fill="url(#g)" />
    </svg>
  </AbsoluteFill>
);

const Headline: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const words = text.split(' ');
  return (
    <div style={{position: 'absolute', top: 230, left: 90, right: 90, fontFamily: 'Inter Display', fontWeight: 700, fontSize: 92, lineHeight: 1.08, color: INK, letterSpacing: -2}}>
      {words.map((w, i) => {
        const accent = w.startsWith('*');
        const clean = w.replace(/\*/g, '');
        const p = ease(f, fps, i * 3, 14);
        return <span key={i} style={{display: 'inline-block', marginRight: 22, transform: `translateY(${(1 - p) * 40}px)`, opacity: p,
          ...(accent ? {fontFamily: 'Charter, DejaVu Serif', fontStyle: 'italic', fontWeight: 400, color: RED} : {})}}>{clean}</span>;
      })}
    </div>
  );
};

const Kicker: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame();
  const n = Math.floor(interpolate(f, [0, 18], [0, text.length], {extrapolateRight: 'clamp'}));
  return <div style={{position: 'absolute', top: 150, left: 92, fontFamily: 'JetBrains Mono', fontSize: 34, color: '#7a726a'}}>{text.slice(0, n)}</div>;
};

const Captions: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const words = text.split(/\s+/);
  const weights = words.map(w => w.length + 2); const tot = weights.reduce((a, b) => a + b, 0);
  const speak = (dur - 0.25) * fps; let acc = 0;
  const starts = weights.map(w => { const s = acc / tot * speak; acc += w; return s; });
  let cur = starts.findIndex((s, i) => f >= s && (i === words.length - 1 || f < starts[i + 1])); if (cur < 0) cur = 0;
  const chunk = Math.floor(cur / 3) * 3; const shown = words.slice(chunk, chunk + 3);
  return (
    <div style={{position: 'absolute', bottom: 680, left: 60, right: 60, textAlign: 'center'}}>
      {shown.map((w, i) => {
        const on = chunk + i === cur;
        return <span key={chunk + i} style={{display: 'inline-block', margin: '0 12px', fontFamily: 'Inter', fontWeight: 900, fontSize: 84, textTransform: 'uppercase',
          color: on ? '#fff' : INK, background: on ? RED : 'rgba(255,255,255,0.85)', padding: '4px 18px', borderRadius: 14, transform: `rotate(${on ? -2 : 0}deg) scale(${on ? 1.08 : 1})`,
          boxShadow: '0 6px 0 rgba(0,0,0,0.15)'}}>{w}</span>;
      })}
    </div>
  );
};

const Card: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <div style={{background: '#fff', borderRadius: 36, boxShadow: '0 24px 60px rgba(40,30,20,0.18), 0 4px 0 rgba(0,0,0,0.06)', border: `4px solid ${INK}`, ...style}}>{children}</div>
);

const Visual: React.FC<{v: any; dur: number}> = ({v, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const p = ease(f, fps, 6, 10);
  const bob = Math.sin(f / 9) * 10;
  const wrap: React.CSSProperties = {position: 'absolute', top: 440, left: 0, right: 0, height: 600, display: 'flex', alignItems: 'center', justifyContent: 'center'};
  if (v.type === 'emoji') {
    return <div style={wrap}>
      <div style={{fontSize: 300, transform: `scale(${p}) translateY(${bob}px) rotate(${Math.sin(f / 14) * 5}deg)`, filter: 'drop-shadow(0 30px 30px rgba(0,0,0,0.25))'}}>{v.emoji}</div>
      {(v.side || []).map((e: string, i: number) => { const q = ease(f, fps, 14 + i * 6, 9); const ang = (i / (v.side.length)) * Math.PI * 2 + f / 60;
        return <div key={i} style={{position: 'absolute', fontSize: 130, left: 540 + Math.cos(ang) * 340 - 65, top: 320 + Math.sin(ang) * 250 - 65, transform: `scale(${q})`}}>{e}</div>; })}
      {v.badge && <div style={{position: 'absolute', bottom: 110, transform: `rotate(-4deg) scale(${ease(f, fps, 20, 8)})`, background: '#F6D84A', border: `4px solid ${INK}`, padding: '18px 40px', fontFamily: 'Charter, DejaVu Serif', fontStyle: 'italic', fontSize: 72, color: INK, boxShadow: '0 12px 0 rgba(0,0,0,0.15)'}}>{v.badge}</div>}
    </div>;
  }
  if (v.type === 'stat') {
    return <div style={{...wrap, flexDirection: 'column', gap: 28}}>
      {v.items.map((it: any, i: number) => { const q = ease(f, fps, 8 + i * 12, 12);
        const n = Math.round(interpolate(f, [8 + i * 12, 40 + i * 12], [0, it.value], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
        return <Card key={i} style={{width: 820, padding: '26px 44px', display: 'flex', alignItems: 'center', gap: 40, transform: `translateX(${(1 - q) * (i % 2 ? 900 : -900)}px) rotate(${i % 2 ? 1.5 : -1.5}deg)`}}>
          <div style={{fontSize: 100}}>{it.emoji}</div>
          <div><div style={{fontFamily: 'Inter Display', fontWeight: 800, fontSize: 100, color: it.hot ? RED : INK, lineHeight: 1, whiteSpace: 'nowrap'}}>{n}{it.unit}</div>
          <div style={{fontFamily: 'JetBrains Mono', fontSize: 38, color: '#6b645c'}}>{it.label}</div></div>
        </Card>; })}
    </div>;
  }
  if (v.type === 'bars') {
    return <div style={wrap}><Card style={{width: 860, padding: 56}}>
      {v.items.map((it: any, i: number) => { const w = interpolate(f, [10 + i * 8, 40 + i * 8], [100, it.value], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
        return <div key={i} style={{marginBottom: 44}}>
          <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: 'Inter', fontWeight: 800, fontSize: 52, color: INK}}><span>{it.emoji} {it.label}</span><span style={{color: it.value < 100 ? RED : '#2f8f5b'}}>{Math.round(w)}%</span></div>
          <div style={{height: 54, background: '#eee6dc', borderRadius: 27, marginTop: 14, overflow: 'hidden', border: `3px solid ${INK}`}}><div style={{height: '100%', width: `${w * 0.8}%`, background: it.value < 100 ? RED : '#3fae6e'}} /></div>
        </div>; })}
    </Card></div>;
  }
  if (v.type === 'cta') {
    const pulse = 1 + Math.sin(f / 5) * 0.04;
    return <div style={{...wrap, flexDirection: 'column', gap: 50}}>
      <div style={{fontSize: 260, transform: `scale(${p}) translateY(${bob}px)`}}>{v.emoji || '👉'}</div>
      <div style={{transform: `scale(${ease(f, fps, 12, 8) * pulse})`, background: RED, color: '#fff', fontFamily: 'Inter', fontWeight: 900, fontSize: 90, padding: '30px 90px', borderRadius: 80, border: `5px solid ${INK}`, boxShadow: '0 14px 0 rgba(0,0,0,0.2)'}}>{v.label || 'FOLLOW'}</div>
    </div>;
  }
  return null;
};

const POSE_CYCLE: any[] = ['wave','point','open','think','shrug','point','open','cross'];
export const Short: React.FC<{spec: any}> = ({spec}) => {
  const {fps} = useVideoConfig();
  let start = 0;
  const tones = ['#F3EDE4', '#EFE6D8', '#F4EEE6'];
  return (
    <AbsoluteFill style={{background: '#F3EDE4'}}>
      {spec.scenes.map((sc: any, i: number) => {
        const d = spec.durs[i]; const from = Math.round(start * fps); start += d;
        const len = Math.round(d * fps) + (i === spec.scenes.length - 1 ? 15 : 0);
        return <Sequence key={i} from={from} durationInFrames={len}>
          <SceneWrap len={len}>
            <Paper tone={tones[i % 3]} />
            <Kicker text={`// ${String(i + 1).padStart(2, '0')} · ${sc.kicker}`} />
            <Headline text={sc.headline} />
            <Visual v={sc.visual} dur={d} />
            <Character pose={sc.pose || POSE_CYCLE[i % POSE_CYCLE.length]} prevPose={i ? (spec.scenes[i-1].pose || POSE_CYCLE[(i-1) % POSE_CYCLE.length]) : 'wave'} env={(spec.envs || [])[i] || []} />
            <Captions text={sc.vo} dur={d} />
            <Audio src={staticFile(`${spec.audioDir}/s${i}.wav`)} />
          </SceneWrap>
        </Sequence>;
      })}
      <div style={{position: 'absolute', bottom: 0, left: 0, height: 14, background: RED, width: '100%'}} />
    </AbsoluteFill>
  );
};

const SceneWrap: React.FC<{len: number; children: React.ReactNode}> = ({len, children}) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 8], [60, 0], {extrapolateRight: 'clamp'});
  const o = interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{transform: `translateX(${x}px)`, opacity: o}}>{children}</AbsoluteFill>;
};
