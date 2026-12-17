import React from 'react';
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Raleway';
import {C, Card, Clip, Spec, Word, easeIn, easeOut, gradienteFormas, gradienteMarca} from './theme';

const {fontFamily} = loadFont('normal', {weights: ['300', '700', '800']});

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// Entrada ease-out, permanencia, salida ease-in (nunca lineal).
const lifecycle = (frame: number, start: number, dur: number, inF = 9, outF = 9) => {
  const a = interpolate(frame, [start, start + inF], [0, 1], {...clamp, easing: easeOut});
  const b = interpolate(frame, [start + dur - outF, start + dur], [1, 0], {...clamp, easing: easeIn});
  return Math.min(a, b);
};

const colorOf = (c?: Card['color']) => (c === 'mostaza' ? C.mostaza : c === 'azul' ? C.azul : C.aguamarina);

// Zoom de camara con origen en la linea de los ojos; escala siempre >= 1.
const Zoomed: React.FC<{spec: Spec; children: React.ReactNode}> = ({spec, children}) => {
  const frame = useCurrentFrame();
  const fps = spec.fps;
  let scale = 1;
  for (const z of spec.zooms) {
    const s = z.at * fps;
    const inF = 0.45 * fps;
    const outF = 0.6 * fps;
    const e = Math.min(
      interpolate(frame, [s, s + inF], [0, 1], {...clamp, easing: easeOut}),
      interpolate(frame, [s + z.dur * fps - outF, s + z.dur * fps], [1, 0], {...clamp, easing: easeIn}),
    );
    scale = Math.max(scale, 1 + (z.scale - 1) * e);
  }
  const eye = spec.layout?.eyeLine ?? 29;
  return <AbsoluteFill style={{transform: `scale(${scale})`, transformOrigin: `50% ${eye}%`}}>{children}</AbsoluteFill>;
};

const LogoPill: React.FC<{k: number}> = ({k}) => (
  <div style={{
    position: 'absolute', top: 54 * k, left: 40 * k, padding: `${10 * k}px ${18 * k}px`, borderRadius: 18 * k,
    background: C.panel, backdropFilter: 'blur(8px)', border: '1px solid rgba(255,255,255,0.14)',
  }}>
    <Img src={staticFile('logo-color-texto-blanco.webp')} style={{height: 54 * k, display: 'block'}} />
  </div>
);

const LowerThird: React.FC<{k: number; program: string; from: number; fps: number}> = ({k, program, from, fps}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame, [from * fps, from * fps + 10], [0, 1], {...clamp, easing: easeOut});
  return (
    <div style={{
      position: 'absolute', left: 40 * k, right: 40 * k, bottom: 70 * k, padding: `${14 * k}px ${22 * k}px`,
      borderRadius: 16 * k, background: C.panel, backdropFilter: 'blur(8px)', borderLeft: `${6 * k}px solid ${C.mostaza}`,
      opacity: o, transform: `translateY(${(1 - o) * 24 * k}px)`, fontFamily, color: C.blanco,
    }}>
      <div style={{fontSize: 20 * k, fontWeight: 700, letterSpacing: 2 * k, opacity: 0.8}}>INSTITUTO EDUCATIVO DIGITAL</div>
      <div style={{fontSize: 36 * k, fontWeight: 800, letterSpacing: -0.5 * k, lineHeight: 1.1}}>{program}</div>
    </div>
  );
};

const CardView: React.FC<{c: Card; k: number; fps: number; top: number}> = ({c, k, fps, top}) => {
  const frame = useCurrentFrame();
  const t = lifecycle(frame, c.at * fps, c.dur * fps);
  const side = c.side ?? 'left';
  const dx = side === 'bottom' ? 0 : (side === 'left' ? -1 : 1) * (1 - t) * 90 * k;
  const dy = side === 'bottom' ? (1 - t) * 60 * k : 0;
  const pos: React.CSSProperties =
    side === 'bottom'
      ? {left: 40 * k, right: 40 * k, top: `${top}%`}
      : side === 'left'
        ? {left: 40 * k, width: 520 * k, top: `${top}%`}
        : {right: 40 * k, width: 520 * k, top: `${top}%`};
  const main = c.accent ? C.coral : C.blanco;
  return (
    <div style={{
      position: 'absolute', ...pos, opacity: t, transform: `translate(${dx}px, ${dy}px)`,
      background: C.panel, backdropFilter: 'blur(8px)', border: '1px solid rgba(255,255,255,0.16)',
      borderTop: `${8 * k}px solid ${colorOf(c.color)}`, borderRadius: 22 * k,
      boxShadow: '0 12px 32px rgba(0,0,0,0.45)', padding: `${20 * k}px ${26 * k}px`, fontFamily, color: C.blanco,
    }}>
      {c.title && (
        <div style={{fontSize: (c.kind === 'stat' ? 62 : 40) * k, fontWeight: 800, letterSpacing: -1 * k, lineHeight: 1.05, color: main, whiteSpace: c.kind === 'stat' ? 'nowrap' : 'normal'}}>
          {c.title}
        </div>
      )}
      {c.sub && <div style={{fontSize: 28 * k, fontWeight: 300, marginTop: 6 * k, lineHeight: 1.2}}>{c.sub}</div>}
      {c.items && c.items.map((it, i) => {
        const o = interpolate(frame, [c.at * fps + 8 + i * (c.dur * fps - 20) / c.items!.length, c.at * fps + 18 + i * (c.dur * fps - 20) / c.items!.length], [0, 1], {...clamp, easing: easeOut});
        return <div key={it} style={{fontSize: 34 * k, fontWeight: 700, marginTop: 8 * k, opacity: o, transform: `translateX(${(1 - o) * 24 * k}px)`}}>{it}</div>;
      })}
    </div>
  );
};

// Subtitulos completos: 1 a 3 palabras por bloque, palabra activa en mostaza.
const chunks = (words: Word[]): Word[][] => {
  const out: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    if (cur.length >= 3 || /[.,;:?!]$/.test(w.w)) { out.push(cur); cur = []; }
  }
  if (cur.length) out.push(cur);
  return out;
};

const Subtitles: React.FC<{spec: Spec; k: number; top: number}> = ({spec, k, top}) => {
  const frame = useCurrentFrame();
  const t = frame / spec.fps;
  const list = React.useMemo(() => chunks(spec.words), [spec.words]);
  const idx = list.findIndex((g, i) => t >= g[0].t0 && t < (list[i + 1] ? list[i + 1][0].t0 : g[g.length - 1].t1 + 0.2));
  if (idx < 0) return null;
  const g = list[idx];
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: `${top}%`, display: 'flex', justifyContent: 'center'}}>
      <div style={{
        padding: `${10 * k}px ${26 * k}px`, borderRadius: 18 * k, background: C.panel, backdropFilter: 'blur(8px)',
        border: '1px solid rgba(255,255,255,0.14)', boxShadow: '0 8px 24px rgba(0,0,0,0.45)', fontFamily,
        fontSize: 54 * k * (spec.layout?.subSize ?? 1), fontWeight: 800, letterSpacing: -0.5 * k, color: C.blanco, whiteSpace: 'nowrap',
      }}>
        {g.map((w, i) => (
          <span key={i} style={{color: t >= w.t0 && t < w.t1 ? C.mostaza : C.blanco}}>{w.w}{i < g.length - 1 ? ' ' : ''}</span>
        ))}
      </div>
    </div>
  );
};


const StockBackground: React.FC<{spec: Spec}> = ({spec}) => {
  const {fps} = spec;
  return (
    <AbsoluteFill style={{background: C.nocheA}}>
      {(spec.clips ?? []).map((c, i) => (
        <Sequence key={i} from={Math.round(c.at * fps)} durationInFrames={Math.round(c.dur * fps)}>
          <ClipView c={c} fps={fps} />
        </Sequence>
      ))}
      {/* velo oscuro para que subtitulos y tarjetas se lean sobre cualquier clip */}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(21,21,43,0.35) 0%, rgba(21,21,43,0.15) 40%, rgba(21,21,43,0.55) 100%)'}} />
    </AbsoluteFill>
  );
};

const ClipView: React.FC<{c: Clip; fps: number}> = ({c, fps}) => {
  const frame = useCurrentFrame();
  const n = Math.max(1, Math.round(c.dur * fps));
  const scale = interpolate(frame, [0, n], [1.0, 1.06], clamp); // push-in lento
  const fade = interpolate(frame, [0, 6], [0, 1], clamp);
  return (
    <AbsoluteFill style={{opacity: fade}}>
      <OffthreadVideo src={staticFile(c.src)} startFrom={Math.round((c.from ?? 0) * fps)} muted
        style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${scale})`}} />
    </AbsoluteFill>
  );
};

const Closing: React.FC<{spec: Spec; k: number}> = ({spec, k}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const o = (s: number) => interpolate(frame, [s, s + 10], [0, 1], {...clamp, easing: easeOut});
  const slogan = o(Math.round(0.15 * fps));
  const wa = o(Math.round(Math.min(1.4, spec.closing.dur * 0.5) * fps));
  return (
    <AbsoluteFill style={{background: gradienteMarca, fontFamily, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{position: 'absolute', top: -140 * k, left: -90 * k, width: 420 * k, height: 420 * k, borderRadius: 80 * k, transform: 'rotate(45deg)', background: gradienteFormas, opacity: 0.9}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 150 * k, height: 3 * k, background: C.mostaza, opacity: 0.8}} />
      <Img src={staticFile('logo-color-texto-blanco.webp')} style={{width: 760 * k, opacity: o(0), transform: `translateY(${(1 - o(0)) * 20 * k}px)`}} />
      {spec.closing.slogan !== false && (
        <Img src={staticFile('eslogan-blanco.png')} style={{width: 760 * k, marginTop: 70 * k, opacity: slogan, transform: `translateY(${(1 - slogan) * 20 * k}px)`}} />
      )}
      {spec.closing.whatsapp && (
        <div style={{
          marginTop: 70 * k, padding: `${18 * k}px ${40 * k}px`, borderRadius: 60 * k, background: C.aguamarina, color: C.blanco,
          fontSize: 46 * k, fontWeight: 800, opacity: wa, transform: `translateY(${(1 - wa) * 20 * k}px)`,
        }}>
          WhatsApp {spec.closing.whatsapp}
        </div>
      )}
    </AbsoluteFill>
  );
};

export const Edit: React.FC<{spec: Spec}> = ({spec}) => {
  const {fps} = spec;
  const k = spec.width / 1080;
  const cardTop = spec.layout?.cardTop ?? 50;
  const subTop = spec.layout?.subTop ?? (spec.mode === 'stock' ? 46 : 70);
  const endF = Math.round(spec.duration * fps);
  return (
    <AbsoluteFill style={{background: C.nocheA}}>
      <Sequence from={0} durationInFrames={endF}>
        {spec.mode === 'stock' ? (
          <>
            <StockBackground spec={spec} />
            {spec.audio && <Audio src={staticFile(spec.audio)} />}
          </>
        ) : (
          <Zoomed spec={spec}>
            <OffthreadVideo src={staticFile(spec.video as string)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </Zoomed>
        )}
        <LogoPill k={k} />
        {spec.program && <LowerThird k={k} program={spec.program} from={spec.programFrom ?? 0} fps={fps} />}
        {spec.cards.map((c, i) => <CardView key={i} c={c} k={k} fps={fps} top={cardTop} />)}
        <Subtitles spec={spec} k={k} top={subTop} />
      </Sequence>
      <Sequence from={endF} durationInFrames={Math.round(spec.closing.dur * fps)}>
        <Closing spec={spec} k={k} />
      </Sequence>
    </AbsoluteFill>
  );
};
