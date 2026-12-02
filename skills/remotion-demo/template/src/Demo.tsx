import { AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame } from 'remotion'
import { activeAt, cursorAt, segmentFrames, sourceSecAt, zoomAt, type DemoProps } from './timeline'

const FONT = '"Hiragino Sans", "Hiragino Kaku Gothic ProN", "Noto Sans JP", "Yu Gothic", system-ui, sans-serif'
const PAD = 0.04 // padding around the picture, a fraction of the output's short side

export const Demo = (p: DemoProps) => {
  const frame = useCurrentFrame()
  const sec = sourceSecAt(p, frame)
  const { width: W, height: H } = p.output
  const pad = Math.round(Math.min(W, H) * PAD)
  const pw = W - pad * 2
  const ph = H - pad * 2
  // the whole take, sized so the crop fills the picture box
  const vw = pw / p.crop.width
  const vh = ph / p.crop.height
  const zoom = zoomAt(p.zooms, sec)
  const cursor = cursorAt(p.clicks, sec)
  const unit = Math.min(W, H) / 100

  let from = 0
  const clips = p.segments.map((s, i) => {
    const n = segmentFrames(s, p.fps)
    const el = (
      <Sequence key={i} from={from} durationInFrames={n} layout="none">
        <OffthreadVideo
          src={staticFile(p.video)}
          trimBefore={Math.round(s.startSec * p.fps)}
          playbackRate={s.rate}
          muted
          style={{ position: 'absolute', left: -p.crop.x * vw, top: -p.crop.y * vh, width: vw, height: vh }}
        />
      </Sequence>
    )
    from += n
    return el
  })

  return (
    <AbsoluteFill style={{ background: 'linear-gradient(135deg, #1e2a4a 0%, #3b2f5c 55%, #5b3a5e 100%)' }}>
      <div
        style={{
          position: 'absolute', left: pad, top: pad, width: pw, height: ph, overflow: 'hidden',
          borderRadius: unit * 1.6, boxShadow: `0 ${unit}px ${unit * 4}px rgba(0,0,0,0.45)`, background: '#000',
        }}
      >
        <div
          style={{
            position: 'absolute', inset: 0, transformOrigin: '0 0',
            transform: `translate(${zoom.tx * pw}px, ${zoom.ty * ph}px) scale(${zoom.scale})`,
          }}
        >
          {clips}
          {activeAt(p.blurs ?? [], sec).map((b, i) => (
            <div
              key={`b${i}`}
              style={{
                position: 'absolute', left: b.x * pw, top: b.y * ph, width: b.width * pw, height: b.height * ph,
                backdropFilter: `blur(${unit * 1.5}px)`, background: 'rgba(128,128,128,0.25)', borderRadius: unit * 0.6,
              }}
            />
          ))}
          {cursor && (
            <div style={{ position: 'absolute', left: cursor.x * pw, top: cursor.y * ph }}>
              {cursor.ripple !== null && (
                <div
                  style={{
                    position: 'absolute', width: unit * 8, height: unit * 8, left: -unit * 4, top: -unit * 4,
                    borderRadius: '50%', border: `${unit * 0.5}px solid rgba(255,255,255,${1 - cursor.ripple})`,
                    transform: `scale(${0.3 + cursor.ripple * 0.9})`, background: `rgba(80,140,255,${0.35 * (1 - cursor.ripple)})`,
                  }}
                />
              )}
              <svg width={unit * 4} height={unit * 4} viewBox="0 0 24 24" style={{ position: 'absolute', left: -unit * 0.4, top: -unit * 0.2, filter: 'drop-shadow(0 1px 2px rgba(0,0,0,0.5))' }}>
                <path d="M3 2 L3 20 L8 15 L11.5 22 L14.5 20.5 L11 13.5 L18 13.5 Z" fill="#111" stroke="#fff" strokeWidth={1.5} strokeLinejoin="round" />
              </svg>
            </div>
          )}
        </div>
      </div>
      {activeAt(p.callouts, sec).map((c, i) => (
        <Box key={`c${i}`} text={c.text} y={c.y} size={unit * 4.2} weight={700} />
      ))}
      {activeAt(p.captions, sec).map((c, i) => (
        <Box key={`t${i}`} text={c.text} y={94} size={unit * 3.2} weight={500} />
      ))}
    </AbsoluteFill>
  )
}

const Box = ({ text, y, size, weight }: { text: string; y: number; size: number; weight: number }) => (
  <div style={{ position: 'absolute', left: 0, right: 0, top: `${y}%`, transform: 'translateY(-50%)', display: 'flex', justifyContent: 'center' }}>
    <div
      style={{
        fontFamily: FONT, fontSize: size, fontWeight: weight, color: '#fff', background: 'rgba(0,0,0,0.72)',
        padding: `${size * 0.35}px ${size * 0.8}px`, borderRadius: size * 0.4, maxWidth: '86%', textAlign: 'center', lineHeight: 1.35,
      }}
    >
      {text}
    </div>
  </div>
)
