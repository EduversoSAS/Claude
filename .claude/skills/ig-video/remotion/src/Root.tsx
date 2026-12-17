import React from 'react';
import {Composition, staticFile} from 'remotion';
import {Edit} from './Edit';
import type {Spec} from './theme';

const fallback: Spec = {
  video: 'vocero.mp4', fps: 30, width: 1080, height: 1920, duration: 10,
  words: [], cards: [], zooms: [], closing: {dur: 3},
};

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Edit"
    component={Edit}
    width={fallback.width}
    height={fallback.height}
    fps={fallback.fps}
    durationInFrames={300}
    defaultProps={{spec: fallback}}
    calculateMetadata={async () => {
      const spec: Spec = await (await fetch(staticFile('edit.json'))).json();
      return {
        durationInFrames: Math.ceil((spec.duration + spec.closing.dur) * spec.fps),
        fps: spec.fps,
        width: spec.width,
        height: spec.height,
        props: {spec},
      };
    }}
  />
);
