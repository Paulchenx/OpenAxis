![OpenAxis · Six-axis robot arm concept](assets/banner.png)

**English** · [Deutsch](README.de.md)　|　[Design study](cad/README.md) · [Roadmap](ROADMAP.md) · [Discussions](https://github.com/Paulchenx/OpenAxis/discussions)

# OpenAxis

OpenAxis is a six-axis robot arm project for makers, students and anyone curious about how robots work. The goal is to build an affordable arm that you can take apart, understand and adapt in a small workshop.

**Early design stage.** You can explore the first CAD concept and the engineering calculations today. There is no working prototype or build guide yet.

<p align="center"><a href="cad/README.md"><img src="assets/rotation.gif" width="370" alt="A rotating view of the silver OpenAxis arm with blue joint covers"></a></p>

> **Example model only.** The camera moves around a fixed pose. The shape, dimensions and components may change. [Still image](cad/concept.png)

## What we want to build

Imagine changing a gripper, replacing a worn gear or trying a different motor without rebuilding the arm. That is why the design starts with replaceable joint modules, interchangeable tools and editable FreeCAD files.

| Design goal | What it means for OpenAxis |
|---|---|
| Six independently controlled axes | Position and orient a tool in a small workspace. |
| 600 mm reach | Aim for a useful working distance across a bench. |
| €500 hardware ceiling | Keep cost the priority and determine payload through testing. |
| Workshop fabrication | Print as many parts as practical and use standard bearings, shafts and metal tubing where needed. |

All figures are targets. The full parts cost, usable reach, accuracy and payload remain open.

## Where the project stands

**Available now** · The [FreeCAD and STEP models](cad/README.md) show the exterior. The [load study](Feasibility.md) and [budget comparison](Architecture.md) explain the assumptions behind the concept.

**Next question** · How much weight can we keep away from the wrist? Moving a motor closer to the base could reduce the load on the shoulder. The trade-off is a longer transmission that may flex. We want to compare both arrangements before choosing a joint design.

**Longer term** · The plan includes custom gearboxes, control electronics, motion planning, a simulator and illustrated assembly instructions. Each stage depends on the results of the previous one. See the [roadmap](ROADMAP.md) for what needs to be verified.

## Explore or follow along

- [Download the CAD example for personal use](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-CAD-0.2.0-alpha.2.zip) or [try the Python tools](guide/START.md).
- [Read the changelog](CHANGELOG.md) for published milestones. Updates may be occasional during development.
- [Ask a question](https://github.com/Paulchenx/OpenAxis/discussions) or [help check a calculation](https://github.com/Paulchenx/OpenAxis/issues). Contributions in English and German are welcome.

[Contributing](CONTRIBUTING.md) · [Community guidelines](CODE_OF_CONDUCT.md) · [Security](SECURITY.md)

## Licensing

[MIT tools ZIP](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-Tools-0.2.0-alpha.2.zip) · [CAD terms](LICENSES/Personal-Use.md) · [File map](LICENSES/files.csv) · [Full release](https://github.com/Paulchenx/OpenAxis/releases/tag/v0.2.0-alpha.2)

The [software tools](LICENSES/MIT.txt) are MIT-licensed, including commercial use. The [example design](LICENSES/Personal-Use.md) is available for private, non-commercial study, modification and personal builds. Separate permission is required for redistribution or commercial use of covered design materials, subject to existing rights. Branding is reserved. See the [file-by-file scope](LICENSE).
