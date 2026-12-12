# OpenAxis | Robot arm loads and gear ratios

How much of a small robot arm's shoulder torque goes into lifting the arm itself? In this example, 6.65 N·m out of 9.59 N·m at a 0.5 kg payload. Moving motors closer to the base may matter as much as choosing a larger reducer.

This early study supports a proposed six-axis educational arm with a 600 mm reach and a €500 hardware ceiling. Reach, cost and payload are design goals. No prototype or rated load exists.

## What changes when the arm has to move at a fixed speed?

At a higher reduction ratio the motor must turn faster to keep the same joint speed. Its available torque can drop enough to cancel the extra leverage. Compare your own motor data with a single command.

```sh
python drive_curve.py example_synthetic.csv --output-speed 0.5 --payload 0.5
```

**Illustrative inputs only.** The example CSV is synthetic, with no claimed hardware performance. These results use 70% forward efficiency, zero rotor inertia and no reducer torque cap. The example J2 screening requirement is 15.76 N·m.

| Ratio | Motor rad/s | Available N·m | Margin N·m |
|---:|---:|---:|---:|
| 40 | 20 | 16.80 | +1.04 |
| 60 | 30 | 21.00 | +5.24 |
| 80 | 40 | 19.04 | +3.28 |
| 90 | 45 | 17.01 | +1.25 |
| 100 | 50 | 14.00 | −1.76 |
| 150 | 75 | outside curve | unknown |

The calculator interpolates linearly between neighbouring points, never extrapolates and reports a blank margin outside the curve. Use --rotor in kg·m² and --limit in N·m for the same operating conditions. Efficiency, rotor inertia and cap apply to every ratio in a single run. Run separate comparisons for different hardware. [Prepare a CSV and reproduce a result](../CONTRIBUTING.md).

## Mechanical concept

[![OpenAxis solid model with silver links and blue joint covers](../cad/concept.png)](../cad/README.md)

**Example model only.** The design, dimensions and components may change as development continues.

[FreeCAD model](../cad/OpenAxis.FCStd) · [STEP geometry](../cad/OpenAxis.step) · [Parameters and verification](../cad/README.md)

This is a static shape study. The load calculations use their own idealised mass and geometry assumptions. The CAD envelopes are not production parts.


## Reproduce the study

Run the commands below from the repository root with Python 3.11 or later. The calculation tools use only the standard library.

```sh
python -m unittest -v
python load_cases.py
python load_cases.py --payload 0.75
```

The default command prints six joints at six payloads as CSV. The last example evaluates 0.75 kg of payload in addition to the assumed tool. Expect 11.06568 N·m static shoulder torque. Compare with [reference rows](../LoadCases.csv) and inspect the [equations and body assumptions](../Feasibility.md). The [architecture study](../Architecture.md) includes the preliminary cost breakdown.

## Compare shoulder gear ratios at fixed motor speed

```sh
python gearbox.py --help
python gearbox.py --payload 5 --ratios 90 150
python gearbox.py --payload 5 --ratios 90 150 --rotor 0.0001
python gearbox.py --payload 1 --ratios 40 60 90 --limit 25
```

The example assumes 0.6 N·m available at a motor speed of 20 rad/s, with 70% total forward efficiency. For a belt and reducer in series, multiply their ratios and separately multiply their efficiencies. A 3:1 belt and 30:1 reducer give 90:1 overall. Supply the actual running torque at the chosen speed. Holding torque cannot establish it.

| Ratio | Output rad/s | Available N·m, rotor omitted | Available N·m, example rotor 0.0001 kg·m² |
|---:|---:|---:|---:|
| 40 | 0.500 | 16.80 | 16.58 |
| 90 | 0.222 | 37.80 | 36.67 |
| 150 | 0.133 | 63.00 | 59.85 |

The 5 kg example needs 60.35 N·m at J2 including the illustrative multiplier. **The 150:1 result changes sign** when the example rotor inertia is included. This is a sensitivity study. No 5 kg capacity has been demonstrated.

For reduction i and motor inertia J, the calculation uses

- Output speed = motor speed / i
- Available output torque = (motor torque − J × i × 2 rad/s²) × i × efficiency
- Optional output cap = applicable gearbox torque limit at this duty
- Margin = capped available torque − 1.5 × single-axis J2 demand

A blank limit means the reducer rating is unchecked. Negative available torque means the assumed acceleration cannot be sustained even before the external load. The motor operating point and the from-rest load screen are combined for comparison only. Acceleration and speed are not a simulated trajectory.

## Scope and contributions

One horizontal pose, one accelerating joint at a time. The model omits transmission inertia, elasticity, simultaneous motion, heat and braking. Positive margin cannot qualify an arm for lifting. Do not use the scripts to control hardware.

Contributions are welcome. A useful next step is an independent gravity calculation or a measured motor curve with voltage, driver settings, speed and temperature. Please include units, distinguish measurements from assumptions and run the test suite before proposing a change.

## License

[MIT tools](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-Tools-0.2.0-alpha.2.zip) · [Personal-use CAD package](https://github.com/Paulchenx/OpenAxis/releases/download/v0.2.0-alpha.2/OpenAxis-CAD-0.2.0-alpha.2.zip)

The calculation tools use [MIT](../LICENSES/MIT.txt). The example geometry has [separate personal use terms](../LICENSES/Personal-Use.md). See the [licence map](../LICENSE).
