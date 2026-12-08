# Screen-space glassy water: attribution and implementation scope

The offline renderer in `renderer.py` adapts the particle depth/thickness reconstruction pipeline from the following open-source projects. The original source files, original license notices, retrieval URLs, and Git blob hashes are retained under `vendor/`.

## xuxmin/pbf

Repository: https://github.com/xuxmin/pbf  
License: MIT — Copyright (c) 2020 Xianmin Xu  
Original notice: `vendor/xuxmin-pbf/LICENSE`

Adapted rendering stages are sphere-front depth splatting, additive sphere-chord thickness, surface filtering, normal reconstruction, and water shading, from `js/shaders/ssf/ssfDepth.js`, `ssfThick.js`, `ssfSmoothDepth.js`, `ssfRestoreNormal.js`, and `ssfShading.js`.

## nikolai3d/waterfall

Repository: https://github.com/nikolai3d/waterfall  
License: MIT — Copyright (c) 2026 Nikolai Svakhin  
Original notice: `vendor/nikolai3d-waterfall/LICENSE`

The implementation translates these portions of `src/shaders.js` into NumPy/SciPy operations for the calibrated orthographic inset camera:

- Additive view-direction chord thickness and front-surface depth reconstruction.
- Center-anchored, separable narrow-range depth filtering (`fsBlur`), with tiny gap closure requiring supported water on both sides. The silhouette is not broadly blurred or grown.
- Normal reconstruction using the smoother-sided finite difference (`fsComposite`).
- Thickness-driven background refraction, Beer–Lambert channel attenuation, power-five Schlick Fresnel, and narrow specular reflections (`fsComposite`).

## Local surfboard integration

`sampling.py` adds dense finite-thickness samples to the existing curved rail-ejection sheets and uses the existing gravity/drag-driven droplet positions for rounded terminal beads. `renderer.py` supplies the calibrated projection, fitted backdrop behind protected foreground, analytic reflection environment, restrained water-surface layer, higher-contrast optical tuning, alpha composition, and supersampled output.

The source dashboard, board pose, pressure-map animation, labels, timing, and quarter-speed replay remain source-frame data. The compositing pipeline explicitly protects their pixels.

This is a rendering upgrade to an illustrative reduced gravity-wave and ballistic-droplet model. The complete upstream PBF, SPH, or FLIP solver is not integrated, and this replay should not be described as a calibrated engineering CFD simulation. Dense 3D reconstruction samples improve the coherence and optical volume of the water; they do not imply a new incompressibility solve.

Both complete MIT license notices must accompany redistribution of the adapted source. The copies are retained in the two vendor directories.
