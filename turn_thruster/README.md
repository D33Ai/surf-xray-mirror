# Surf X-Ray — Stronger turn bank and thruster spray

This revision adds a deeper bank into the surf turns and a broader glassy spray fan linked to the three-fin cluster and loaded tail/rail. The surrounding dashboard, existing metric values, labels, footage, audio, and replay sequence are preserved.

The full renderer, supporting arrays, and archived checks are packaged in the [complete source bundle](../Surf-X-Ray-Mirror-GitHub-Release.zip).

## Board motion

`board.py` reprojects the original high-resolution board pixels once, including their existing continuous pressure texture. The original heading is retained. Source-time motion keys increase the illustrative roll to approximately −22° to +24° while keeping pitch modest and heave restrained. A small screen settlement maintains clearance from the fixed percentage labels. The same source-time poses are used in the quarter-speed replay.

The exported attitude is a visual model, not measured board telemetry. Increased tilt is explicitly requested; pixel identity to the former board pose is therefore not an appropriate preservation claim. Fixed UI pixels and the newly rendered deck's protection from the water layer are checked separately.

## Thruster fan

`fan.py` places a pair of side-fin regions ahead of a trailing center-fin region. Their approximate normalized positions are x/y/z = (−0.61, ±0.17, −0.063) and (−0.86, 0, −0.067), where positive x points toward the nose. These are representative layout values, not recovered measurements of the physical fin set.

Fin roots follow the banked board pose, including pitch, heave, and label-clearance offsets. Smooth bank, contact, turn-rate, and immersion factors weight the ejection. Overlapping sheets create one asymmetric tail fan, with the loaded side dominant and the center wake filling the trailing flow. A raised dry fin fades out. Released water follows analytic gravity/drag trajectories in its emission-time heading, so it lags the board's redirect rather than rigidly spinning with it.

The established dense rail surface, glassy depth/thickness reconstruction, refraction, and reflective edges remain. Dense staggered samples avoid a regular particle-grid appearance. The water is rendered at 1080 × 980 internally and downsampled into the existing 540 × 490 inset.

This is an illustrative reduced fluid visualization, not a full two-phase CFD calculation or a measurement of fin forces. The effect represents fin/tail-driven spray blended with the loaded rail; it does not attribute all visible spray exclusively to the fins.

## Sources and provenance

- FCS describes the paired side-fin plus center-fin thruster arrangement: https://www.surffcs.com/collections/thrusters/performance-core
- Shormann, Oggiano, and in het Panhuis (2020), *Numerical CFD Investigation of Shortboard Surfing: Fin Design vs. Cutback Turn Performance*, illustrates the importance of coupled roll, pitch, yaw, and the air–water interface: https://doi.org/10.3390/proceedings2020049132
- Fluid rendering code and MIT repository notices are preserved under `glassy_water/ATTRIBUTION.md` and `glassy_water/vendor/`.

These references support the layout and modelling approach. They do not validate the artistic coefficients or infer hydrodynamic measurements from this video.

## Reproduction

Restore these existing inputs:

1. `source_original/Surf-X-Ray-Cutback-Replay.mp4`: 1080 × 1420 original source; board pixels come from frames 106–692.
2. `deliverables/Surf-X-Ray-3D-Flow-Replay.mp4`: accepted dashboard/audio base.
3. The archived `splash3d/simulation.npz`, motion reference, and source code directories.

Dependencies are Python, NumPy, SciPy, Pillow, and FFmpeg. Render and validate with:

```bash
python turn_thruster/export.py --layers --video --workers 6 --supersample 2
python turn_thruster/validate_delivery.py
```

The delivery is H.264 MP4 at 1080 × 1420, 30 fps, 587 frames, and approximately 19.567 seconds. Audio packets are copied unchanged. H.264 delivery is lossy; exact pre-encode protection and decoded quality are reported distinctly in `delivery_validation/validation.json`.

Intermediate PNG sequences are omitted from the source archive because the commands recreate them. `motion_keyframes.json`, `board_validation.json`, `fan_validation.json`, `geometry.json`, `render_stats.json`, and `compositing_checks.json` retain the parameters and validation evidence.
