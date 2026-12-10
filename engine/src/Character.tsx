import React from 'react';
import {useCurrentFrame, useVideoConfig, spring, interpolate} from 'remotion';

// Original presenter "Milo": round face, backwards red cap, big eyes, teal hoodie.
const SKIN = '#F4C7A1', SKIN_D = '#E2A97F', HOOD = '#2F8C7A', HOOD_D = '#246E60', CAP = '#E0533D', HAIR = '#3B2A20', INK = '#1d1b19';

type Pose = 'point' | 'open' | 'shrug' | 'wave' | 'think' | 'cross';
// [upperAngle, foreAngle] for left (viewer's left) and right arms, degrees from hanging down.
const POSES: Record<Pose, {l: [number, number]; r: [number, number]; brow: number}> = {
  point: {l: [20, 10], r: [-150, -10], brow: 1},
  open: {l: [55, 50], r: [-55, -50], brow: 0.6},
  shrug: {l: [70, 110], r: [-70, -110], brow: 1},
  wave: {l: [15, 5], r: [-130, -40], brow: 0.5},
  think: {l: [20, 10], r: [-40, -140], brow: -0.4},
  cross: {l: [35, 120], r: [-35, -120], brow: -0.2},
};

const Arm: React.FC<{x: number; y: number; up: number; fore: number; side: 1 | -1; wave?: number}> = ({x, y, up, fore, side, wave = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${up})`}>
    <rect x={-22} y={0} width={44} height={105} rx={22} fill={HOOD} stroke={INK} strokeWidth={5} />
    <g transform={`translate(0 95) rotate(${fore + wave})`}>
      <rect x={-19} y={0} width={38} height={95} rx={19} fill={HOOD} stroke={INK} strokeWidth={5} />
      <circle cx={0} cy={105} r={26} fill={SKIN} stroke={INK} strokeWidth={5} />
      <rect x={side * 4 - 6} y={70} width={12} height={34} rx={6} fill={SKIN} stroke={INK} strokeWidth={4} transform={`rotate(${side * -25} 0 100)`} />
    </g>
  </g>
);

export const Character: React.FC<{pose: Pose; env: number[]; prevPose?: Pose}> = ({pose, env, prevPose}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = spring({frame: f, fps, config: {damping: 11, mass: 0.7}});
  const a = POSES[prevPose || 'open'], b = POSES[pose] || POSES.open;
  const mix = (p: number, q: number) => p + (q - p) * t;
  const amp = env[Math.min(f, env.length - 1)] ?? 0;
  const mouth = 6 + amp * 34;
  const blink = (f % 95) > 90 ? 0.1 : 1;
  const bob = Math.sin(f / 8) * 6 + amp * 6;
  const tilt = Math.sin(f / 23) * 3;
  const wave = pose === 'wave' ? Math.sin(f / 3) * 18 : 0;
  const brow = mix(a.brow, b.brow) * 10 + amp * 6;
  const enter = interpolate(t, [0, 1], [0, 1]);
  return (
    <svg width={580} height={674} viewBox="0 0 400 465" style={{position: 'absolute', bottom: -40, right: 150, overflow: 'visible', filter: 'drop-shadow(0 20px 25px rgba(0,0,0,0.25))'}}>
      <g transform={`translate(0 ${bob})`}>
        {/* body */}
        <path d="M70 465 C70 330 120 290 200 290 C280 290 330 330 330 465 Z" fill={HOOD} stroke={INK} strokeWidth={6} />
        <path d="M150 300 Q200 350 250 300" fill={HOOD_D} stroke={INK} strokeWidth={5} />
        <line x1={182} y1={318} x2={178} y2={380} stroke="#fff" strokeWidth={6} strokeLinecap="round" />
        <line x1={218} y1={318} x2={222} y2={380} stroke="#fff" strokeWidth={6} strokeLinecap="round" />
        <Arm x={110} y={320} up={mix(a.l[0], b.l[0])} fore={mix(a.l[1], b.l[1])} side={-1} />
        <Arm x={290} y={320} up={mix(a.r[0], b.r[0])} fore={mix(a.r[1], b.r[1])} side={1} wave={wave} />
        {/* head */}
        <g transform={`rotate(${tilt} 200 200)`}>
          <rect x={180} y={250} width={40} height={45} fill={SKIN_D} stroke={INK} strokeWidth={5} />
          <ellipse cx={118} cy={190} rx={20} ry={26} fill={SKIN} stroke={INK} strokeWidth={5} />
          <ellipse cx={282} cy={190} rx={20} ry={26} fill={SKIN} stroke={INK} strokeWidth={5} />
          <ellipse cx={200} cy={180} rx={88} ry={96} fill={SKIN} stroke={INK} strokeWidth={6} />
          {/* hair tufts + backwards cap */}
          <path d="M120 140 Q130 90 200 84 Q270 90 280 140 Q250 118 200 118 Q150 118 120 140 Z" fill={HAIR} stroke={INK} strokeWidth={5} />
          <path d="M115 128 Q120 62 200 58 Q280 62 285 128 Q245 108 200 108 Q155 108 115 128 Z" fill={CAP} stroke={INK} strokeWidth={6} />
          <path d="M262 92 Q320 96 330 120 Q300 122 270 112 Z" fill={CAP} stroke={INK} strokeWidth={5} />
          <circle cx={200} cy={60} r={8} fill={CAP} stroke={INK} strokeWidth={4} />
          {/* brows */}
          <path d={`M150 ${142 - brow} Q165 ${134 - brow} 180 ${142 - brow}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />
          <path d={`M220 ${142 - brow} Q235 ${134 - brow} 250 ${142 - brow}`} stroke={INK} strokeWidth={7} fill="none" strokeLinecap="round" />
          {/* eyes */}
          <g transform={`translate(0 175) scale(1 ${blink}) translate(0 -175)`}>
            <ellipse cx={165} cy={175} rx={19} ry={23} fill="#fff" stroke={INK} strokeWidth={5} />
            <ellipse cx={235} cy={175} rx={19} ry={23} fill="#fff" stroke={INK} strokeWidth={5} />
            <circle cx={168} cy={178} r={10} fill={INK} />
            <circle cx={238} cy={178} r={10} fill={INK} />
            <circle cx={171} cy={174} r={3.5} fill="#fff" />
            <circle cx={241} cy={174} r={3.5} fill="#fff" />
          </g>
          {/* cheeks */}
          <ellipse cx={140} cy={215} rx={14} ry={8} fill="#F09A86" opacity={0.6} />
          <ellipse cx={260} cy={215} rx={14} ry={8} fill="#F09A86" opacity={0.6} />
          {/* mouth */}
          <path d={`M172 226 Q200 ${226 + mouth * 0.25} 228 226 Q226 ${228 + mouth} 200 ${230 + mouth} Q174 ${228 + mouth} 172 226 Z`} fill="#7A2E2A" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
          <path d={`M182 ${230 + mouth * 0.7} Q200 ${236 + mouth * 0.6} 218 ${230 + mouth * 0.7}`} stroke="#E86A6A" strokeWidth={6} fill="none" opacity={amp > 0.15 ? 1 : 0} strokeLinecap="round" />
        </g>
      </g>
      <g opacity={enter} />
    </svg>
  );
};
