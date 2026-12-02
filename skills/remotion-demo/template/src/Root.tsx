import { Composition } from 'remotion'
import { Demo } from './Demo'
import { durationInFrames, type DemoProps } from './timeline'

const placeholder: DemoProps = {
  video: 'take.mp4',
  fps: 30,
  durationSec: 1,
  crop: { x: 0, y: 0, width: 1, height: 1 },
  segments: [{ startSec: 0, endSec: 1, rate: 1 }],
  zooms: [],
  clicks: [],
  callouts: [],
  captions: [],
  output: { width: 1280, height: 720, pad: 0 },
}

export const RemotionRoot = () => (
  <Composition
    id="Demo"
    component={Demo}
    defaultProps={placeholder}
    durationInFrames={30}
    fps={30}
    width={1280}
    height={720}
    calculateMetadata={({ props }) => ({
      durationInFrames: durationInFrames(props),
      fps: props.fps,
      width: props.output.width,
      height: props.output.height,
    })}
  />
)
