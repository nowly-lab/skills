import React from 'react';
import {AbsoluteFill,Audio,Composition,Easing,Img,OffthreadVideo,Sequence,interpolate,staticFile,useCurrentFrame} from 'remotion';
import data from './data.json';
const FONT = '"Hiragino Sans", "Hiragino Kaku Gothic ProN", sans-serif';
const inOut = (f: number, len: number) => interpolate(f, [0, 5, len - 4, len], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
// Small, one line, low in the frame: the voice carries the talk, the picture stays free.
const Caption: React.FC<{text: string; len: number}> = ({text, len}) => {
  const f = useCurrentFrame();
  const y = interpolate(f, [0, 7], [8, 0], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 985, textAlign: 'center', fontFamily: FONT, fontWeight: 600, fontSize: 33, letterSpacing: 1.5, color: '#fff', opacity: inOut(f, len), transform: `translateY(${y}px)`, textShadow: '0 1px 3px rgba(40,34,28,.75), 0 0 14px rgba(40,34,28,.55)'}}>{text}</div>;
};
const End: React.FC = () => {
  const f = useCurrentFrame();
  const s = (d: number): React.CSSProperties => ({opacity: interpolate(f, [d, d + 9], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}), transform: `translateY(${interpolate(f, [d, d + 12], [14, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)})}px)`});
  return <AbsoluteFill style={{fontFamily: FONT, color: '#4A4038', opacity: interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'}), background: '#F3EEE6'}}>
    <Img src={staticFile('end.jpg')} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(18px)', opacity: .35, transform: 'scale(1.08)'}}/>
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 90}}>
      <Img src={staticFile('icon.jpg')} style={{width: 190, height: 190, borderRadius: 95, border: '5px solid #fff', ...s(2)}}/>
      <div style={{fontSize: 28, fontWeight: 600, marginTop: 20, letterSpacing: 1, ...s(4)}}>{data.handle}</div>
      <div style={{fontSize: 44, fontWeight: 700, marginTop: 54, letterSpacing: 1, ...s(8)}}>{data.end}</div>
      <div style={{fontSize: 27, fontWeight: 400, marginTop: 22, ...s(12)}}>{data.endSub}</div>
    </AbsoluteFill>
  </AbsoluteFill>;
};
const Reel: React.FC = () => <AbsoluteFill style={{background: '#000'}}>
  <OffthreadVideo src={staticFile(data.video)} muted/>
  {data.lines.map((l) => <Sequence key={l.src} from={l.from}><Audio src={staticFile(l.src)}/></Sequence>)}
  {data.lines.flatMap((l) => l.caps).map((c) => <Sequence key={c.from} from={c.from} durationInFrames={c.to - c.from}><Caption text={c.t} len={c.to - c.from}/></Sequence>)}
  <Sequence from={data.videoFrames}><End/></Sequence>
</AbsoluteFill>;
export const Root: React.FC = () => <Composition id="Reel" component={Reel} width={720} height={1280} fps={30} durationInFrames={data.frames}/>;
