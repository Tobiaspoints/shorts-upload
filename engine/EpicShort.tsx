import React from 'react';
import {Character} from './Character';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring, random} from 'remotion';

// "Epic" style for shorts.9 (Dec 2026 rework): dark cinematic themes, frame 0 fully composed,
// persistent question + countdown clock (open loop), big stroked captions, no follow CTA.
const YEL = '#FFD84A', RED = '#FF3B3B', WHITE = '#ffffff';
const FONT = 'Inter, DejaVu Sans, sans-serif';
const sp = (f: number, fps: number, delay = 0, damping = 12) => spring({frame: f - delay, fps, config: {damping, mass: 0.6}});

const THEMES: Record<string, {top: string; bottom: string; glow: string; parts: string}> = {
  space: {top: '#02030a', bottom: '#0b1030', glow: 'rgba(120,140,255,0.35)', parts: 'stars'},
  sky: {top: '#0b2a5a', bottom: '#5aa0e6', glow: 'rgba(255,230,150,0.45)', parts: 'clouds'},
  fire: {top: '#120202', bottom: '#5a0d02', glow: 'rgba(255,120,30,0.55)', parts: 'embers'},
  ocean: {top: '#021226', bottom: '#04365a', glow: 'rgba(60,200,255,0.35)', parts: 'bubbles'},
  ice: {top: '#0a2030', bottom: '#7fc6e6', glow: 'rgba(220,250,255,0.5)', parts: 'snow'},
  night: {top: '#03040c', bottom: '#1a1640', glow: 'rgba(255,200,90,0.3)', parts: 'city'},
  toxic: {top: '#020a04', bottom: '#123a10', glow: 'rgba(140,255,80,0.35)', parts: 'bubbles'},
  gold: {top: '#140c00', bottom: '#4a3000', glow: 'rgba(255,200,60,0.5)', parts: 'stars'},
};

const Particles: React.FC<{kind: string}> = ({kind}) => {
  const f = useCurrentFrame();
  const N = kind === 'city' ? 0 : 46;
  const out: React.ReactNode[] = [];
  for (let i = 0; i < N; i++) {
    const rx = random(`x${i}`), ry = random(`y${i}`), rs = random(`s${i}`);
    let x = rx * 1080, y = ry * 1920, size = 3 + rs * 6, op = 0.4 + rs * 0.5, color = '#fff', br = '50%';
    if (kind === 'stars') { op = 0.3 + 0.7 * Math.abs(Math.sin(f / (12 + rs * 20) + i)); size = 2 + rs * 4; }
    if (kind === 'embers') { y = (ry * 1920 - f * (3 + rs * 5)) % 1920; if (y < 0) y += 1920; x += Math.sin(f / 15 + i) * 20; color = rs > 0.5 ? '#ffb040' : '#ff5a1a'; }
    if (kind === 'bubbles') { y = (ry * 1920 - f * (1.5 + rs * 3)) % 1920; if (y < 0) y += 1920; size = 6 + rs * 16; color = 'rgba(200,240,255,0.5)'; op = 0.5; }
    if (kind === 'snow') { y = (ry * 1920 + f * (2 + rs * 3)) % 1920; x += Math.sin(f / 20 + i) * 30; size = 4 + rs * 8; }
    if (kind === 'clouds') { size = 220 + rs * 260; y = ry * 900; x = ((rx * 1500 + f * (0.6 + rs)) % 1600) - 300; op = 0.12; br = '50%'; }
    out.push(<div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: kind === 'clouds' ? size * 0.45 : size, borderRadius: br, background: color, opacity: op, filter: kind === 'clouds' ? 'blur(30px)' : undefined, boxShadow: kind === 'embers' ? `0 0 ${size * 2}px ${color}` : undefined}} />);
  }
  if (kind === 'city') {
    let x = 0, k = 0;
    while (x < 1080) {
      const w = 70 + random(`w${k}`) * 110, h = 260 + random(`h${k}`) * 520;
      out.push(<div key={'b' + k} style={{position: 'absolute', left: x, bottom: 0, width: w, height: h, background: '#05060d', borderTop: '2px solid #1d2350'}}>
        {Array.from({length: 18}).map((_, j) => <div key={j} style={{position: 'absolute', left: 10 + (j % 3) * (w / 3.4), top: 20 + Math.floor(j / 3) * 60, width: 12, height: 18,
          background: random(`l${k}-${j}`) > 0.45 ? '#ffd27a' : '#1a1d33', opacity: 0.8}} />)}
      </div>);
      x += w + 4; k++;
    }
  }
  return <AbsoluteFill>{out}</AbsoluteFill>;
};

const Background: React.FC<{theme: string; flash?: boolean}> = ({theme, flash}) => {
  const f = useCurrentFrame();
  const t = THEMES[theme] || THEMES.space;
  const fl = flash ? interpolate(f, [0, 2, 10], [0, 0.85, 0], {extrapolateRight: 'clamp'}) : 0;
  return <AbsoluteFill style={{background: `linear-gradient(180deg, ${t.top}, ${t.bottom})`}}>
    <div style={{position: 'absolute', left: 540 - 700, top: 830 - 700, width: 1400, height: 1400, borderRadius: '50%', background: `radial-gradient(closest-side, ${t.glow}, rgba(0,0,0,0))`, transform: `scale(${1 + Math.sin(f / 20) * 0.05})`}} />
    <Particles kind={t.parts} />
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.7) 100%)'}} />
    {fl > 0 && <AbsoluteFill style={{background: '#fff', opacity: fl}} />}
  </AbsoluteFill>;
};

// Persistent top HUD: progress bar + the question. Visible at frame 0.
const Hud: React.FC<{q: string; total: number}> = ({q, total}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const words = q.split(' ');
  return <>
    <div style={{position: 'absolute', top: 0, left: 0, height: 12, width: `${Math.min(1, f / (total * fps)) * 100}%`, background: YEL}} />
    <div style={{position: 'absolute', top: 120, left: 60, right: 60, textAlign: 'center', fontFamily: FONT, fontWeight: 900, fontSize: q.replace(/\*/g, '').length > 44 ? 64 : 78, lineHeight: 1.05, color: WHITE, textTransform: 'uppercase', letterSpacing: -1, textShadow: '0 6px 0 #000, 0 0 30px rgba(0,0,0,0.8)'}}>
      {words.map((w, i) => { const a = w.startsWith('*'); return <span key={i} style={{marginRight: 18, display: 'inline-block', color: a ? YEL : WHITE}}>{w.replace(/\*/g, '')}</span>; })}
    </div>
  </>;
};

const Clock: React.FC<{text: string}> = ({text}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const p = sp(f, fps, 0, 10);
  const blink = Math.floor(f / 8) % 2;
  return <div style={{position: 'absolute', top: 410, left: 0, right: 0, display: 'flex', justifyContent: 'center'}}>
    <div style={{transform: `scale(${0.85 + 0.15 * p})`, background: 'rgba(0,0,0,0.65)', border: `4px solid ${RED}`, borderRadius: 60, padding: '12px 34px', display: 'flex', alignItems: 'center', gap: 18,
      fontFamily: 'JetBrains Mono, DejaVu Sans Mono, monospace', fontWeight: 700, fontSize: 46, color: WHITE, letterSpacing: 2}}>
      <div style={{width: 22, height: 22, borderRadius: 11, background: RED, opacity: blink ? 1 : 0.3}} />{text}
    </div>
  </div>;
};

const Captions: React.FC<{text: string; dur: number}> = ({text, dur}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const words = text.split(/\s+/);
  const weights = words.map(w => w.length + 2); const tot = weights.reduce((a, b) => a + b, 0);
  const speak = (dur - 0.2) * fps; let acc = 0;
  const starts = weights.map(w => { const s = acc / tot * speak; acc += w; return s; });
  let cur = starts.findIndex((s, i) => f >= s && (i === words.length - 1 || f < starts[i + 1])); if (cur < 0) cur = 0;
  const chunk = Math.floor(cur / 3) * 3; const shown = words.slice(chunk, chunk + 3);
  return <div style={{position: 'absolute', top: 1150, left: 40, right: 40, textAlign: 'center'}}>
    {shown.map((w, i) => { const on = chunk + i === cur;
      return <span key={chunk + i} style={{display: 'inline-block', margin: '0 12px', fontFamily: FONT, fontWeight: 900, fontSize: on ? 84 : 76, textTransform: 'uppercase',
        color: on ? YEL : WHITE, WebkitTextStroke: '4px #000', textShadow: '0 8px 0 #000, 0 0 20px rgba(0,0,0,0.9)', transform: `scale(${on ? 1.06 : 1})`}}>{w}</span>; })}
  </div>;
};

const Visual: React.FC<{v: any}> = ({v}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const p = sp(f, fps, 0, 10);
  const wrap: React.CSSProperties = {position: 'absolute', top: 520, left: 0, right: 0, height: 600, display: 'flex', alignItems: 'center', justifyContent: 'center'};
  const pop = 0.9 + 0.1 * p; // never invisible, so frame 0 is composed
  if (v.type === 'hero') {
    const mv = v.fx === 'fall' ? interpolate(f, [0, 40], [-200, 60], {extrapolateRight: 'clamp'}) : Math.sin(f / 9) * 12;
    const rot = v.fx === 'spin' ? f * 4 : Math.sin(f / 14) * 5;
    const sc = v.fx === 'grow' ? interpolate(f, [0, 60], [0.6, 1.35], {extrapolateRight: 'clamp'}) : v.fx === 'shrink' ? interpolate(f, [0, 60], [1.2, 0.35], {extrapolateRight: 'clamp'}) : pop;
    return <div style={wrap}>
      <div style={{fontSize: 380, transform: `translateY(${mv}px) rotate(${rot}deg) scale(${sc})`, filter: 'drop-shadow(0 0 50px rgba(255,255,255,0.35))'}}>{v.emoji}</div>
      {(v.side || []).map((e: string, i: number) => { const q = sp(f, fps, 6 + i * 5, 9); const ang = (i / v.side.length) * Math.PI * 2 + f / 50;
        return <div key={i} style={{position: 'absolute', fontSize: 130, left: 540 + Math.cos(ang) * 360 - 65, top: 300 + Math.sin(ang) * 240 - 65, transform: `scale(${q})`}}>{e}</div>; })}
      {v.tag && <div style={{position: 'absolute', bottom: -10, transform: `rotate(-3deg) scale(${0.6 + 0.4 * sp(f, fps, 8, 8)})`, background: RED, color: WHITE, fontFamily: FONT, fontWeight: 900, fontSize: 84, padding: '10px 40px', borderRadius: 18, border: '5px solid #000', boxShadow: '0 10px 0 #000'}}>{v.tag}</div>}
    </div>;
  }
  if (v.type === 'stat') {
    const n = interpolate(f, [0, 30], [v.from ?? 0, v.value], {extrapolateRight: 'clamp'});
    const shown = Math.abs(v.value) >= 100 ? Math.round(n).toLocaleString('en-GB') : (Math.round(n * 10) / 10).toString();
    return <div style={{...wrap, flexDirection: 'column', gap: 10}}>
      {v.emoji && <div style={{fontSize: 200, transform: `scale(${pop})`}}>{v.emoji}</div>}
      <div style={{fontFamily: FONT, fontWeight: 900, fontSize: Math.min(200, Math.floor(1450 / Math.max(1, `${v.prefix || ''}${Math.abs(v.value) >= 100 ? Math.round(v.value).toLocaleString('en-GB') : v.value}${v.unit || ''}`.length))), color: v.hot ? RED : YEL, lineHeight: 1, WebkitTextStroke: '6px #000', textShadow: '0 12px 0 #000', whiteSpace: 'nowrap'}}>{v.prefix || ''}{shown}{v.unit || ''}</div>
      <div style={{fontFamily: FONT, fontWeight: 800, fontSize: 52, color: WHITE, textTransform: 'uppercase', textShadow: '0 4px 0 #000'}}>{v.label}</div>
    </div>;
  }
  if (v.type === 'versus') {
    const l = sp(f, fps, 0, 10), r = sp(f, fps, 8, 10);
    return <div style={{...wrap, gap: 30}}>
      {[[v.left, v.leftLabel, l, -1], [v.right, v.rightLabel, r, 1]].map(([e, lab, q, s]: any, i) => <React.Fragment key={i}>
        {i === 1 && <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 110, color: RED, WebkitTextStroke: '4px #000', transform: `scale(${0.6 + 0.4 * sp(f, fps, 4, 6)})`}}>{v.mid || 'VS'}</div>}
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', transform: `translateX(${(1 - q) * s * 120}px)`}}>
          <div style={{fontSize: 200}}>{e}</div>
          <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 48, color: WHITE, textTransform: 'uppercase', textShadow: '0 4px 0 #000', maxWidth: 340, textAlign: 'center'}}>{lab}</div>
        </div></React.Fragment>)}
    </div>;
  }
  if (v.type === 'meter') {
    const val = interpolate(f, [4, 45], [v.from, v.to], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
    const pct = Math.max(0, Math.min(100, val / (v.max || 100) * 100));
    const bad = v.to < v.from;
    return <div style={{...wrap, flexDirection: 'column', gap: 30}}>
      <div style={{fontSize: 180}}>{v.emoji}</div>
      <div style={{fontFamily: FONT, fontWeight: 900, fontSize: 60, color: WHITE, textShadow: '0 4px 0 #000', textTransform: 'uppercase'}}>{v.label}: <span style={{color: bad ? RED : YEL}}>{Math.round(val)}{v.unit || '%'}</span></div>
      <div style={{width: 860, height: 80, borderRadius: 40, border: '6px solid #fff', background: 'rgba(0,0,0,0.5)', overflow: 'hidden'}}>
        <div style={{height: '100%', width: `${pct}%`, background: bad ? RED : YEL}} />
      </div>
    </div>;
  }
  if (v.type === 'swarm') {
    const items: string[] = v.items;
    return <div style={{...wrap, flexWrap: 'wrap', padding: '0 80px', gap: 20}}>
      {items.map((e, i) => { const q = sp(f, fps, i * 3, 9); return <div key={i} style={{fontSize: 140, transform: `scale(${0.4 + 0.6 * q}) rotate(${Math.sin(f / 8 + i) * 8}deg)`}}>{e}</div>; })}
    </div>;
  }
  return null;
};

const POSE_CYCLE: any[] = ['point', 'open', 'shrug', 'think', 'point', 'cross', 'open', 'wave'];
export const EpicShort: React.FC<{spec: any}> = ({spec}) => {
  const {fps} = useVideoConfig();
  const total = spec.durs.reduce((a: number, b: number) => a + b, 0);
  let start = 0;
  return <AbsoluteFill style={{background: '#000'}}>
    {spec.scenes.map((sc: any, i: number) => {
      const d = spec.durs[i]; const from = Math.round(start * fps); start += d;
      const len = (i === spec.scenes.length - 1 ? 100000 : Math.round(start * fps) - from);
      const fx = sc.visual?.fx;
      return <Sequence key={i} from={from} durationInFrames={len}>
        <Scene sc={sc} i={i} d={d} spec={spec} shake={fx === 'shake' || fx === 'flash'} flash={fx === 'flash'} />
      </Sequence>;
    })}
    <Hud q={spec.question} total={total} />
    {spec.bed && <Audio src={staticFile(`${spec.audioDir}/bed.wav`)} volume={0.22} />}
  </AbsoluteFill>;
};

const Scene: React.FC<{sc: any; i: number; d: number; spec: any; shake: boolean; flash: boolean}> = ({sc, i, d, spec, shake, flash}) => {
  const f = useCurrentFrame();
  const punch = i === 0 ? 1 : interpolate(f, [0, 6], [1.12, 1], {extrapolateRight: 'clamp'});
  const amp = shake ? interpolate(f, [0, 18], [26, 0], {extrapolateRight: 'clamp'}) : 0;
  const sx = amp * (random(`sx${f}`) - 0.5) * 2, sy = amp * (random(`sy${f}`) - 0.5) * 2;
  const pose = sc.pose || POSE_CYCLE[i % POSE_CYCLE.length];
  const prev = i === 0 ? pose : (spec.scenes[i - 1].pose || POSE_CYCLE[(i - 1) % POSE_CYCLE.length]);
  return <AbsoluteFill style={{transform: `translate(${sx}px, ${sy}px) scale(${punch})`}}>
    <Background theme={sc.bg || spec.theme || 'space'} flash={flash} />
    {sc.clock && <Clock text={sc.clock} />}
    <div style={{position: 'absolute', inset: 0, transform: `scale(${f >= 54 ? interpolate(f % 54, [0, 7], [1.08, 1], {extrapolateRight: 'clamp'}) : 1})`}}><Visual v={sc.visual} /></div>
    <Captions text={sc.cap || sc.vo} dur={d} />
    <div style={{position: 'absolute', inset: 0, transform: 'scale(0.82)', transformOrigin: '85% 100%'}}>
      <Character pose={pose} prevPose={prev} env={spec.envs[i]} />
    </div>
    <Audio src={staticFile(`${spec.audioDir}/s${i}.wav`)} />
  </AbsoluteFill>;
};
