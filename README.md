# OpenAxis | Robot arm loads and gear ratios

How much of a small robot arm's shoulder torque goes into lifting the arm itself? In this example, 6.65 N·m out of 9.59 N·m at a 0.5 kg payload. Moving motors closer to the base may matter as much as choosing a larger reducer.

This early study supports a proposed six-axis educational arm with a 600 mm reach and a €500 hardware ceiling. Reach, cost and payload are design goals. No prototype or rated load exists.

## Reproduce the study

Use Python 3.11 and its standard library in this folder.

```sh
python -m unittest -v
python load_cases.py
python load_cases.py --payload 0.75
```

The default command prints six joints at six payloads as CSV. The last example evaluates 0.75 kg of payload in addition to the assumed tool. Expect 11.06568 N·m static shoulder torque. Compare with [reference rows](LoadCases.csv) and inspect the [equations and body assumptions](Feasibility.md). The [architecture study](Architecture.md) includes the preliminary cost breakdown.

## Compare shoulder gear ratios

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

The software and accompanying software documentation use the [MIT License](LICENSE). No hardware design files are included.
