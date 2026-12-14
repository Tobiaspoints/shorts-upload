import React from 'react';
import {Composition} from 'remotion';
import {Short} from './Short';
import {EpicShort} from './EpicShort';
const meta = async ({props}: any) => {
  const spec = props.spec;
  const total = spec.durs.reduce((a: number, b: number) => a + b, 0);
  return {durationInFrames: Math.ceil(total * 30) + 12};
};
export const Root: React.FC = () => (<>
  <Composition id="Short" component={Short} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={{spec: null as any}} calculateMetadata={meta} />
  <Composition id="EpicShort" component={EpicShort} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={{spec: null as any}} calculateMetadata={meta} />
</>);
