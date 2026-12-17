import {Easing} from 'remotion';

// Colores institucionales (Manual de imagen M-GI-02) y tokens del prompt de edicion.
export const C = {
  coral: '#CA5C49',
  mostaza: '#DD9F23',
  azul: '#1B6386',
  aguamarina: '#178192',
  blanco: '#FFFFFF',
  nocheA: '#15152B',
  nocheB: '#2E2E6B',
  panel: 'rgba(29,27,56,0.86)',
};

export const gradienteMarca = 'linear-gradient(90deg, #15152B 0%, #2E2E6B 100%)';
export const gradienteFormas = 'linear-gradient(135deg, #E3B02C 0%, #E6762A 50%, #E5261F 100%)';

export const easeOut = Easing.out(Easing.cubic);
export const easeIn = Easing.in(Easing.cubic);

export type Card = {
  at: number; // segundo de entrada
  dur: number; // segundos en pantalla
  kind?: 'stat' | 'chip' | 'list';
  title?: string;
  sub?: string;
  items?: string[];
  side?: 'left' | 'right' | 'bottom';
  color?: 'aguamarina' | 'mostaza' | 'azul';
  accent?: boolean; // dato clave en coral
};

export type Word = {t0: number; t1: number; w: string};

export type Clip = {at: number; dur: number; src: string; from?: number};

export type Spec = {
  video?: string;
  clips?: Clip[]; // modo stock: clips de fondo (sin vocero)
  audio?: string; // modo stock: voz en off
  mode?: 'vocero' | 'stock';
  fps: number;
  width: number;
  height: number;
  duration: number;
  program?: string;
  programFrom?: number;
  words: Word[];
  cards: Card[];
  zooms: {at: number; dur: number; scale: number}[];
  closing: {dur: number; whatsapp?: string; slogan?: boolean};
  layout?: {cardTop?: number; subTop?: number; eyeLine?: number; subSize?: number};
};
