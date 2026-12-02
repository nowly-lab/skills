// The edit plan made by scripts/plan_edit.py. Every time is in the take's own seconds.
export type Segment = { startSec: number; endSec: number; rate: number }
export type Zoom = { startSec: number; endSec: number; cx: number; cy: number; scale: number }
export type Click = { atSec: number; x: number; y: number }
export type Callout = { startSec: number; endSec: number; text: string; y: number }
export type Caption = { startSec: number; endSec: number; text: string }
export type Blur = { startSec: number; endSec: number; x: number; y: number; width: number; height: number }
export type Crop = { x: number; y: number; width: number; height: number }

export type DemoProps = {
  video: string
  fps: number
  durationSec: number
  crop: Crop
  segments: Segment[]
  zooms: Zoom[]
  clicks: Click[]
  callouts: Callout[]
  captions: Caption[]
  blurs?: Blur[] // fractions of the cropped picture; follow the zoom
  output: { width: number; height: number; pad?: number } // pad: pixels around the picture
}

export const ZOOM_RAMP = 0.5 // seconds to move into and out of a zoom
const CURSOR_MOVE = 0.6 // seconds the cursor travels before a click

export const segmentFrames = (s: Segment, fps: number) =>
  Math.max(1, Math.round(((s.endSec - s.startSec) / s.rate) * fps))

export const durationInFrames = (p: DemoProps) =>
  p.segments.reduce((n, s) => n + segmentFrames(s, p.fps), 0)

/** The take's second shown at an output frame. */
export const sourceSecAt = (p: DemoProps, frame: number): number => {
  let left = frame
  for (const s of p.segments) {
    const n = segmentFrames(s, p.fps)
    if (left < n) return s.startSec + (left / p.fps) * s.rate
    left -= n
  }
  const last = p.segments[p.segments.length - 1]
  return last ? last.endSec : 0
}

const ease = (t: number) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t))
const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v))

const framing = (scale: number, cx: number, cy: number) => ({
  scale,
  // keep the focus near the centre, never showing past the picture's edges
  tx: clamp(0.5 - cx * scale, 1 - scale, 0),
  ty: clamp(0.5 - cy * scale, 1 - scale, 0),
})

/** Scale and offset (fractions of the picture) at a source second. A zoom that starts within
 * ZOOM_RAMP of the previous one's end pans over from it instead of going wide in between. */
export const zoomAt = (zooms: Zoom[], sec: number) => {
  for (let i = 0; i < zooms.length; i++) {
    const z = zooms[i]
    const prev = zooms[i - 1]
    const next = zooms[i + 1]
    const chainedIn = prev !== undefined && z.startSec - prev.endSec < ZOOM_RAMP
    const chainedOut = next !== undefined && next.startSec - z.endSec < ZOOM_RAMP
    const until = chainedOut ? next.startSec : z.endSec + ZOOM_RAMP
    if (sec < z.startSec || sec >= until) continue
    if (sec > z.endSec) {
      if (chainedOut) return framing(z.scale, z.cx, z.cy) // hold; the next zoom pans from here
      return framing(1 + (z.scale - 1) * (1 - ease((sec - z.endSec) / ZOOM_RAMP)), z.cx, z.cy)
    }
    const k = ease((sec - z.startSec) / ZOOM_RAMP)
    if (chainedIn) {
      const scale = prev.scale + (z.scale - prev.scale) * k
      return framing(scale, prev.cx + (z.cx - prev.cx) * k, prev.cy + (z.cy - prev.cy) * k)
    }
    return framing(1 + (z.scale - 1) * k, z.cx, z.cy)
  }
  return { scale: 1, tx: 0, ty: 0 }
}

/** Where the drawn cursor is, and how far into a click ripple (0..1, or null). */
export const cursorAt = (clicks: Click[], sec: number) => {
  if (clicks.length === 0) return null
  const next = clicks.findIndex((c) => c.atSec >= sec)
  const prev = next === -1 ? clicks[clicks.length - 1] : clicks[next - 1]
  let x: number
  let y: number
  if (next === -1) {
    x = prev.x
    y = prev.y
  } else {
    const to = clicks[next]
    const from = prev ?? { x: 0.5, y: 0.6, atSec: to.atSec - CURSOR_MOVE }
    const k = ease((sec - (to.atSec - CURSOR_MOVE)) / CURSOR_MOVE)
    x = from.x + (to.x - from.x) * k
    y = from.y + (to.y - from.y) * k
  }
  const since = prev ? sec - prev.atSec : -1
  return { x, y, ripple: since >= 0 && since < 0.5 ? since / 0.5 : null }
}

export const activeAt = <T extends { startSec: number; endSec: number }>(items: T[], sec: number) =>
  items.filter((i) => sec >= i.startSec && sec < i.endSec)
