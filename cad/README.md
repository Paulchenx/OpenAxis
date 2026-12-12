# OpenAxis · envelope study

![Rendered solid geometry](concept.png)

**Example model only.** The design, dimensions and components may change as development continues.

The body uses cylindrical silver links, paired blue covers, graphite seals and a removable-tool silhouette. The illustration is rendered from the same geometry as the STEP file. All dimensions below are modelling choices in mm. There is no dimensional inference from a commercial robot.

| Element | Assumption |
|---|---|
| J1 mount | 136 diameter, shoulder centre 111 above table |
| J2 → J3 | 260 centre distance in XZ, 50 outer tube diameter |
| J3 → J5 | 240 centre distance in XZ, 40 outer tube diameter |
| Lateral routing | upper +22, forearm −23 along Y |
| J5 → flange face | 73, tilted down and left |
| Joint axes | J1 vertical, J2/J3/J5 parallel to Y, J4/J6 along their tubes |

The pose uses **absolute** elevations 43°, 141° and 214° from +X towards +Z. This is a static visual envelope. The planar straight-line sum to the flange is 573 mm. The load model instead assumes a payload at 600 mm. A further 27 mm along the straight axis would align the projected distance only. Tool geometry, offsets and mass properties remain unresolved.

## Design permissions

[Download both models with their notices](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-CAD-0.2.0-alpha.2.zip) · [Bedingungen auf Deutsch](../LICENSES/DE.md)

The example FCStd, STEP and concept image are covered by the [personal use terms](../LICENSES/Personal-Use.md), subject to earlier rights. The Python scripts remain [MIT-licensed](../LICENSES/MIT.txt). See the [scope notice](../LICENSE). Only submit design changes after reading the [contribution terms](../CONTRIBUTING.md).

## Files and regeneration

- Open OpenAxis.FCStd for 84 named, individually selectable coloured solids. The saved objects are static B-reps. The editable parameters live in concept.py.
- OpenAxis.step is a neutral geometry export. Do not infer joint constraints or colour from this file.
- Run the commands below from a fresh empty directory with the Python interpreter bundled with FreeCAD 1.1 and absolute paths to the scripts. The preview also needs VTK and an OpenGL context.

```sh
python /path/to/cad/concept.py
python /path/to/cad/preview.py
```

Edit the defaults of build() in a working copy to change the pose or lengths. Regenerate both files. The generator rejects pre-existing CAD outputs. Headless output stores the colour in FinishHex. To restore the supplied shading in FreeCAD, select the newly generated document and run the reviewed snippet below in its Python console, then save a new copy.

```python
for obj in App.ActiveDocument.Objects:
    c = obj.FinishHex
    obj.ViewObject.ShapeColor = tuple(int(c[i:i+2],16)/255 for i in (0,2,4))
    obj.ViewObject.DisplayMode = "Shaded"
```

## Verification boundary

The generator checks individual solids, rejects pairwise common volume above 0.0001 mm³ after bounding-box filtering and reimports the STEP file. For this pose, 84 solids yielded 3,486 candidate pairs and no rejected intersections. Touching interfaces are intentional. The model has no internal drives, bearings, cables, real fastener engagement, printable wall thicknesses or tolerance allowances. Motion sweeps, assembly sequence, stiffness and structural tests remain open. No mass estimates should be derived from the solid envelopes.
