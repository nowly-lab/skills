// npm test (node --experimental-strip-types --test test/*.test.ts)
import assert from 'node:assert/strict'
import { test } from 'node:test'
import { cursorAt, durationInFrames, sourceSecAt, zoomAt, type DemoProps, type Zoom } from '../src/timeline.ts'

const props = {
  fps: 30,
  segments: [
    { startSec: 4, endSec: 6, rate: 1 },
    { startSec: 6, endSec: 14, rate: 4 },
    { startSec: 14, endSec: 16.5, rate: 1 },
  ],
} as DemoProps

test('frames follow the kept segments and their rates', () => {
  assert.equal(durationInFrames(props), 60 + 60 + 75)
  assert.equal(sourceSecAt(props, 0), 4)
  assert.equal(sourceSecAt(props, 90), 10)
  assert.equal(sourceSecAt(props, 150), 15)
  assert.equal(sourceSecAt(props, 999), 16.5)
})

const a: Zoom = { startSec: 2, endSec: 4, cx: 0.2, cy: 0.2, scale: 2 }
const b: Zoom = { startSec: 4, endSec: 6, cx: 0.8, cy: 0.8, scale: 2 }

test('a zoom eases in and out and stays inside the picture', () => {
  assert.deepEqual(zoomAt([a], 1), { scale: 1, tx: 0, ty: 0 })
  const full = zoomAt([a], 3)
  assert.equal(full.scale, 2)
  assert.equal(full.tx, 0) // focus near the left edge: clamped, no empty space
  assert.equal(zoomAt([a], 4.5).scale, 1)
  assert.ok(zoomAt([a], 2.25).scale > 1 && zoomAt([a], 2.25).scale < 2)
})

test('chained zooms pan instead of going wide', () => {
  assert.equal(zoomAt([a, b], 4.0).scale, 2)
  assert.equal(zoomAt([a, b], 4.25).scale, 2)
  const mid = zoomAt([a, b], 4.25)
  assert.ok(mid.tx < 0 && mid.tx > -1)
  assert.equal(zoomAt([a, b], 5).tx, -1) // arrived at the right edge
})

test('the cursor travels to each click and ripples after it', () => {
  const clicks = [{ atSec: 2, x: 0.1, y: 0.1 }, { atSec: 5, x: 0.9, y: 0.9 }]
  const after = cursorAt(clicks, 2.2)!
  assert.equal(after.x, 0.1)
  assert.ok(Math.abs(after.ripple! - 0.4) < 1e-9)
  const before = cursorAt(clicks, 4.7)!
  assert.ok(before.x > 0.1 && before.x < 0.9)
  assert.equal(cursorAt(clicks, 9)!.x, 0.9)
  assert.equal(cursorAt([], 1), null)
})
