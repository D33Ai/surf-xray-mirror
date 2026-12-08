# Research notes

## Case and interpretation

The reference clip follows Kellar Moore on a 5′9″ Haydenshapes Holy Hypto. The single-view reconstruction separates image-space measurements from estimated quantities and visual effects. The cutback comparison is exploratory. For example, the pictured 73/27 deck-load split is a pose-based estimate at one frame and should not be interpreted as ground-reaction force.

A real shift should be judged from a sequence, not a single timestamp: pose support degrades when feet overlap, the surfer is small in frame, or spray masks limbs or rails. Projected knee angles also vary with camera perspective. Image-plane hip speed is not physical velocity. No smartwatch, force plate, IMU, independent drone telemetry, or eye tracker was used to validate the pictured signals.

## Model references

- [Roboflow RF-DETR](https://github.com/roboflow/rf-detr) and [RF-DETR Nano ONNX export](https://huggingface.co/Deeds67/rfdetr-nano): detector family documented in JudgeSurf.
- [OpenCV Zoo MediaPipe pose estimation](https://github.com/opencv/opencv_zoo/tree/main/models/pose_estimation_mediapipe): browser pose model family.
- [ONNX Runtime Web](https://github.com/microsoft/onnxruntime/tree/v1.17.3/js/web): documented inference runtime.
- [Flow model](../flow_proxy/README.md), [thruster motion and spray](../turn_thruster/README.md), and [adapted renderer notices](../glassy_water/ATTRIBUTION.md): deterministic visualization layers, not additional ML models.

The detector and pose model are documented for the related tracking pipeline. This package starts from the already-composited replay, not from the original model weights or raw footage. A frontier LLM or a three-model ensemble cannot be verified for this export and is not listed as an inference dependency.

## Validation boundaries

- Numerical residuals and board-mask checks validate the normalized 2D solver, not the flow around a real ridden surfboard.
- Archived compositing checks validate protection of content outside the inset and inside the newly rendered deck/UI before encoding, plus preservation of timing and copied audio. The final H.264 is lossy.
- A proper follow-up would compare repeated turns against synchronized board GPS/IMU, pressure sensors and a second calibrated view, with error and occlusion coverage reported separately. No such validation is claimed here.
