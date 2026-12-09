import React from 'react';
import {Composition, staticFile} from 'remotion';
import {Short} from './Short';
export const Root: React.FC = () => (
  <Composition id="Short" component={Short} width={1080} height={1920} fps={30}
    durationInFrames={300} defaultProps={{spec: null as any}}
    calculateMetadata={async ({props}) => {
      const spec = (props as any).spec;
      const total = spec.durs.reduce((a: number, b: number) => a + b, 0);
      return {durationInFrames: Math.ceil(total * 30) + 15};
    }} />
);
