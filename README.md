[![OpenAxis · Six-axis robot arm concept](assets/banner.png)](https://paulchenx.github.io/OpenAxis/)

[![Calculation tests](https://github.com/Paulchenx/OpenAxis/actions/workflows/tests.yml/badge.svg)](https://github.com/Paulchenx/OpenAxis/actions/workflows/tests.yml)
[![Software MIT](https://img.shields.io/badge/software-MIT-1265ce)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-1265ce)](guide/START.md)
[![FreeCAD](https://img.shields.io/badge/FreeCAD-concept-1265ce)](cad/README.md)

**[Explore the arm and calculator](https://paulchenx.github.io/OpenAxis/)** · [Quick start](guide/START.md) · [Deutsch](guide/DE.md) · [Downloads](https://github.com/Paulchenx/OpenAxis/releases) · [Roadmap](ROADMAP.md) · [Discussions](https://github.com/Paulchenx/OpenAxis/discussions)

# OpenAxis

How much of a robot arm’s torque goes into lifting itself? In our horizontal example the shoulder needs **6.65 N·m before adding a payload**. OpenAxis lets you trace that number back to individual masses and compare gear ratios with your own motor data.

<p align="center"><a href="https://paulchenx.github.io/OpenAxis/"><img src="assets/rotation.gif" width="360" alt="Turntable view of the static OpenAxis concept"></a></p>

> **Example model only.** The design, dimensions and components may change. The rotating preview shows a fixed pose. [View the still image](cad/concept.png).

| Design goal | Current evidence |
|---|---|
| Six independently controlled joints | [FreeCAD](cad/OpenAxis.FCStd) and [STEP](cad/OpenAxis.step) exterior study |
| 600 mm reach | [Reference calculations](Feasibility.md) at a 600 mm payload lever |
| Hardware up to €500 | [Budget study](Architecture.md) with an unresolved cost gap |
| Payload | No tested rating or working prototype |

## Try a calculation

Download and extract the [alpha](https://github.com/Paulchenx/OpenAxis/releases/tag/v0.2.0-alpha.1). Run these commands from the project root with Python 3.11 or later. No additional packages are needed for the calculations.

```sh
python -m unittest -v
python load_cases.py --payload 0.5
python drive_curve.py example_synthetic.csv --ratios 40 60 90 150
```

With the synthetic curve, 60:1 provides **21.00 N·m** at 0.5 rad/s. At the same joint speed, 90:1 provides only **17.01 N·m** because the motor turns faster. The calculator leaves 150:1 blank because the requested speed falls outside the supplied data.

[Understand the equations](Feasibility.md) · [Compare fixed motor speeds](guide/START.md) · [Rebuild the shape study](cad/README.md) · [See changes](CHANGELOG.md)

## Help improve the model

Start with [a unit conversion example](https://github.com/Paulchenx/OpenAxis/issues/1), [check the elbow maths](https://github.com/Paulchenx/OpenAxis/issues/2) or [share a motor curve](https://github.com/Paulchenx/OpenAxis/issues/4). Please describe your inputs and how others can reproduce your result.

[Contributing](CONTRIBUTING.md) · [Community guidelines](CODE_OF_CONDUCT.md) · [Security](SECURITY.md)

Software and accompanying software documentation use the [MIT License](LICENSE). Hardware licensing remains undecided. The calculations do not establish safe lifting capacity.
