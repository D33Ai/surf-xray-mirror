# Surf X-Ray Mirror | Computer Vision for Surf Biomechanics

**Kellar Moore · D33 AI Research**

A single-ride research replay that turns drone footage of a wrapping cutback into a synchronized study of rider posture, board movement, and stance transfer. It pairs the original view with an illustrated skeleton, an estimated sightline, rider and board outlines, a deck-load heat map, and time-aligned motion charts. A quarter-speed replay makes it easier to see when the knees extend and the rider shifts from back foot to front foot.

![Surf X-Ray Mirror dashboard with rider and board tracks, a skeletal overlay, estimated deck load, and time-series charts](surf-xray-mirror.jpg)

## What the replay tracks

| Signal | What to read from it |
| --- | --- |
| Rider and board | Projected landmarks, board outline and heading. Obscured rails may be reconstructed; the board detector's native output is a bounding box, not a measured contour. |
| Pelvis, knees and hip motion | Frame-to-frame image motion, left/right projected knee flexion and hip speed in pixels per second. The skeleton and green head-direction line are illustrations driven by pose, not X-ray imaging or measured gaze. |
| Stance and deck loading | Front/back load share estimated from visible hips and feet along the deck. Through occlusion the trace may be inferred or held; it is not a force or pressure measurement. |
| Ride speed | A ride-specific, camera-adjusted estimate; the dashboard's roughly 25 mph peak (20–30 mph range) is not validated against independent drone GPS, board telemetry, or wave velocity. |
| Board attitude and water | Source-timed heading and illustrative roll, pitch and heave; potential-flow streamlines and a three-fin spray fan rendered for the replay. This is not calibrated 3D CFD or a measurement of fin forces. |

## Models and methods

- **Rider and board detection:** the JudgeSurf vision pipeline documents Roboflow **RF-DETR Nano** (COCO-pretrained; ONNX export) for person and board detection and crop tracking.
- **Pose:** the same pipeline documents OpenCV Zoo's **MediaPipe Pose** landmark model (up to 33 projected landmarks), with **ONNX Runtime Web** for browser inference. The pictured replay uses exported tracking and pose data; its exact per-frame model build and settings were not independently verified for this release.
- **Geometry and motion:** projected joint angles and motion, a stance-based load heuristic, and board reprojection. No separate trained pressure, gaze, or speed model is claimed.
- **Flow and spray:** a deterministic dimensionless 2D potential-flow solve, analytic gravity and drag for spray trajectories, and screen-space water rendering adapted from [xuxmin/pbf](https://github.com/xuxmin/pbf) and [nikolai3d/waterfall](https://github.com/nikolai3d/waterfall). Only the rendering methods were adapted, not the full upstream solvers. See [attribution](glassy_water/ATTRIBUTION.md).

## Source and reproduction

[Download the complete audited source bundle](Surf-X-Ray-Mirror-GitHub-Release.zip) for the replay renderer, geometry, numerical outputs, validation records and upstream notices. Expand the ZIP before running the complete replay pipeline. The root repository also includes the standalone potential-flow solver.

## Run the local flow model

From the repository root, with Python 3.12+:

```sh
python -m pip install -r requirements.txt
python flow_proxy/solve_flow.py
```

This runs without API keys or model downloads. The [flow notes](flow_proxy/README.md) explain the numerical checks. The [thruster-render notes](turn_thruster/README.md) describe how to rebuild the video with FFmpeg and the two authorized input videos, which are not redistributed here. The archived checks in the source bundle document rendering and timing on 587 frames; they do not establish biomechanical or hydrodynamic accuracy.

This release is a research case study and an offline replay/visualization source package, not the private JudgeSurf application. It excludes private video and audio inputs, account configuration, model weights, credentials, and unrelated product source. See [research notes](docs/research-notes.md) for interpretation and validation limits. Third-party source and notices are listed in the attribution file.
