# Board flow inset model

This small deterministic model supplies a restrained flow visualization around the board planform. It solves the two-dimensional incompressible, inviscid streamfunction equation `∇²ψ = 0` on a finite-difference grid. The board boundary has constant streamfunction (impermeable planform); the outer boundary has uniform flow toward `−x`. The numerical domain is larger than the displayed inset to reduce outer-boundary effects.

## Files

The numerical arrays and diagnostic image are included in the [complete source bundle](../Surf-X-Ray-Mirror-GitHub-Release.zip); the solver can regenerate them.

- `solve_flow.py`: reproducible solver and streamline integrator; Python, NumPy, SciPy, Matplotlib.
- `board_flow.npz`: velocities, mask, silhouette, and ready-to-render streamlines.
- `validation.json`: residual and streamline checks.
- `flow_diagnostic.png`: a deliberately brighter inspection image, not intended as the final overlay.

## Coordinate and array conventions

The board nose is `(x=+1, y=0)` and tail is `(x=−1, y=0)`. Its maximum halfwidth is approximately `0.30`. Water flows toward `−x` relative to the board. Coordinates are dimensionless and are not calibrated to the filmed rider's speed.

`x` has 321 entries over `[-1.8, 1.8]`, `y` has 145 entries over `[-0.8, 0.8]`. `u`, `v`, and `solid` have shape `(145,321)`. `streamline_xy` has shape `(22,512,2)`, ordered from nose-side inflow to tail-side outflow. `streamline_time` has shape `(22,512)` and stores dimensionless travel time along each line. `seed_offsets` specifies each line's inflow y offset. `board_outline` is an ordered closed polygon.

For a small moving tracer on streamline `i`, set a phase `t = (speed_scale * source_time + phase_offset) % streamline_time[i,-1]` and linearly interpolate each coordinate against `streamline_time[i]`. Fade it in near `x=+1.8` and out near `x=−1.8`. Rendering only about 10–14 of the 22 paths is likely enough in this small inset.

## Compositing guidance

Project the flow in the water plane beneath the board. Keep its opacity and contrast below the deck's pressure visualization; use desaturated blue-gray. Preserve the main board's texture and pressure pixels. Leave the pressure map above and fully opaque to the flow. Use the original heading/yaw to orient the water frame while animated board pitch, roll, and height change relative to it.

The streamlines include rail deflection and downstream return toward uniform flow. This potential-flow model has no viscous or turbulent wake. Any small tail-wake streaks added by the renderer are illustrative animation.

## Scope

This is a reduced 2D flow solve for visualization. It does not solve three-dimensional water–air free surfaces, waves, spray, planing, fins, turbulent separation, or pressure on the underside of the surfboard. It should not be described as validated CFD of this filmed maneuver. Suggested concise wording: **subtle reduced-flow visualization** or **illustrative water flow**.

## Verification

The relative linear-system residual was `3.80e-15`; discrete divergence away from the solid boundary was below `9.5e-15`. All 22 integrated streamlines remain outside the board mask. These verify this numerical construction, not fidelity to real surfboard hydrodynamics.
