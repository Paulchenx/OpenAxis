# OpenAxis | Engineering notebook 01
12 December 2026 · Analytical screening only · All inputs below are hypotheses unless sourced. No purchased part, CAD geometry, simulation or rating is implied.

## Boundary conditions

Six revolute joints in one horizontal reference pose. x runs outward, z upwards. Base and shoulder coincide in plan. Payload centre at x = 0.600 m, y = 0.020 m, tool mass additional. This defines a horizontal lever, not a reachable dexterous workspace. The straight pose is singular for an aligned elbow. A usable 600 mm task may require longer links. No contact loads. Gravity 9.81 m/s². Forces and moments below are magnitudes.

| Body in order | kg | x (m) | distribution |
|---|---:|---:|---|
| A upper link | 0.50 | 0.13 | uniform rod 0.26 m |
| B elbow unit | 0.55 | 0.26 | point |
| C forearm | 0.35 | 0.38 | uniform rod 0.24 m |
| D wrist assembly | 0.45 | 0.50 | point |
| E tool | 0.20 | 0.56 | point |
| F payload | p | 0.60 | point, only body with y offset |

Moving mass excluding payload 2.05 kg, first moment 0.678 kg·m, centre x = 0.331 m. These are mass allowances for a light, partly remote drive concept. Base hardware omitted. Treat wrist mass as upstream of J5 and the forearm rod as upstream of J4. Actual partitions critical. A local trio of [17HS5425 motors](https://www.berrybase.de/fr/product-datasheet/0192c0b5d229734680ce96a8e0798547/create) at 0.352 kg each exceeds D by 0.606 kg even before gearing. At x = 0.50 m that adds at least 2.97 N·m at J2, about the entire 0.5 kg payload contribution. One [23HS2430](https://www.berrybase.de/fr/product-datasheet/0192c0b66c2e71b291c0b7eddf093ced/create) at 1.648 kg likewise exceeds B. Weigh before freezing architecture.

## Reproducing LoadCases.csv

For each row sum from first body through F. With unit axis u and vector r from pivot to mass, gravity = |Σ u·(r × mg)|. Inertia I = Σ m(|r × u|² + L²/12 for rods perpendicular to u). For the rod term use zero for points and parallel rods. Joint x positions, axes and first bodies below. From rest, accelerate only the selected axis against gravity at 2 rad/s². Single-axis demand = gravity + 2I. Screening = 1.5 × demand, a sensitivity allowance only. Static axial and transverse columns resolve weight along and across u, excluding bearing preload, drive forces and base self-weight.

| Joint | x m | u | first | gravity N·m at 0.5 kg | I kg·m² | demand N·m | demand at 5 kg N·m |
|---|---:|---|---|---:|---:|---:|---:|
| J1 base | 0 | z | A | 0 | 0.45609 | 0.912 | 4.156 |
| J2 shoulder | 0 | y | A | 9.594 | 0.45589 | 10.506 | 40.233 |
| J3 elbow | 0.26 | y | C | 3.728 | 0.10844 | 3.945 | 19.994 |
| J4 roll | 0.40 | x | D | 0.098 | 0.00020 | 0.099 | 0.985 |
| J5 tilt | 0.50 | y | E | 0.608 | 0.00572 | 0.620 | 5.124 |
| J6 tool roll | 0.53 | x | E | 0.098 | 0.00020 | 0.099 | 0.985 |

J4/J6 are particularly incomplete. A bent wrist can convert a much larger lever into roll torque. At 0.10 m perpendicular offset 0.5 kg alone gives 0.491 N·m. Zero yaw gravity does not remove base overturning. Include rotors, cables, friction, real inertia tensors, simultaneous trajectories, external forces and stop profiles before selection. Use τ = M(q)q̈ + C(q,q̇)q̇ + g(q) + friction + JᵀF with a consistent resisting-force convention. Cross-check gravity against potential energy and base reactions.

| p kg | J2 static N·m | J2 single-axis N·m | ×1.5 N·m |
|---:|---:|---:|---:|
| 0 | 6.65 | 7.20 | 10.80 |
| 0.25 | 8.12 | 8.85 | 13.28 |
| 0.50 | 9.59 | 10.51 | 15.76 |
| 1 | 12.54 | 13.81 | 20.71 |
| 2 | 18.42 | 20.41 | 30.62 |
| 5 | 36.08 | 40.23 | 60.35 |

J2 static = 6.65118 + 5.886p. Demand ≈ 7.20295 + 6.606p. If usable output under the same conditions were 16 N·m, this screen permits (16/1.5 − 7.20295)/6.606 ≈ 0.524 kg at J2 alone. A 50 mm further payload offset adds 2.45 N·m static at 5 kg. Halving acceleration saves only 0.456 N·m at 0.5 kg. A hypothetical 4 N·m gravity assist saves 4 N·m in this pose but may drive the empty arm upwards elsewhere. Assess stored energy and broken spring separately.

## Transmission and heat

Assume 0.5 rad/s output and 0.70 forward efficiency. For the 15.76 N·m screen, motor torque = output/(ratio × efficiency), speed = ratio × output speed.

| ratio | motor rad/s | required N·m | at 5 kg screen N·m |
|---:|---:|---:|---:|
| 20 | 10 | 1.126 | 4.311 |
| 40 | 20 | 0.563 | 2.155 |
| 80 | 40 | 0.281 | 1.078 |

At 40:1 and efficiency 0.50–0.85 the 0.5 kg requirement spans 0.788–0.464 N·m. Two stages at 0.84 each yield 0.706. Check [motor speed–torque data](https://www.orientalmotor.com/support/selectionTips.pdf) at actual drive voltage/current and temperature. Add input rotor acceleration Jm × ratio × α at the motor, reflected inertia scales with ratio². Holding torque cannot establish running or unpowered holding capacity.

Illustrative simultaneous torque/speed envelope for J2 only, independent of the from-rest instant above. 10.506 × 0.5 = 5.25 W output. At 70% gear and 60% motor plus driver efficiency, input ≈ 12.51 W, gear loss 2.25 W, electrical drive loss 5.00 W. At 5 kg equivalent input ≈ 47.90 W. At rest use winding Σ I_rms²R, e.g. two phases each 1.5 A RMS and 1 Ω give 4.5 W per motor or 27 W for six identical holds, excluding electronics. These examples do not size the supply. Measure bus peaks, regeneration, hold and RMS duty. Estimate ΔT ≈ loss × measured thermal resistance at equilibrium. Reject if any winding, driver, bearing seat or polymer exceeds its qualified limit including sensor uncertainty.

## Reactions, stiffness and life

At 0.5 kg J1 sees 25.02 N axial from modelled mass and ≈9.59 N·m overturning. Two supports 0.060 m apart need opposing radial reactions ≈160 N each from that couple alone, ≈601 N at 5 kg. Halving spacing doubles this term. J2 sees 25.02 N transverse, ideally 12.51 N per symmetric support before drive forces. J2 drive torque is about its own shaft. A pulley at 0.030 m radius needs tension difference 9.594/0.030 ≈ 320 N, with bearing load depending on both tensions and wrap. Check shaft bending, housings, fasteners, preload, static rating and oscillatory wear using actual supplier data.

Ideal clamped tube, L = 0.60 m, payload only, no joints. I = π(D⁴−d⁴)/64, J = 2I, σ = FLD/(2I), δ = FL³/(3EI), twist = F × 0.020 × L/(GJ), τmax = F × 0.020 × D/(2J). Illustrative isotropic inputs, no material allowables.

| D/d mm | E/G GPa | p kg | σ MPa | δ mm | twist mrad |
|---|---|---:|---:|---:|---:|
| 50/42 | 2/0.75 | 0.5 | 0.478 | 1.146 | 0.255 |
| 50/42 | 2/0.75 | 5 | 4.776 | 11.462 | 2.547 |
| 40/36 | 69/26 | 0.5 | 1.362 | 0.118 | 0.026 |
| 40/36 | 69/26 | 5 | 13.620 | 1.184 | 0.262 |

Different sections, no equal-mass claim. At 0.5 kg the first tube has τmax ≈ 0.008 MPa. Local tooth, insert and flange stresses may dominate. J2 lost motion of 1 mrad alone shifts the tip 0.60 mm. At 9.594 N·m a hypothetical 1 mm elastic budget for this joint alone requires k ≥ 5756 N·m/rad. Measure absolute error, repeatability, reversal hysteresis and drift separately.

Use process-specific [orientation data](https://www.mdpi.com/2076-3417/16/19/9401) and [creep evidence](https://www.mdpi.com/2073-4360/13/23/4132) to plan coupons, never transfer reported strengths directly. Compare XY/Z and actual build direction, wall count, moisture, temperature, hole ovality and insert pull-out. Route primary tension along continuous roads where possible. Measure preload relaxation and backlash growth under sustained load and reversing cycles. For each failure mode require lower-bound resistance divided by upper-bound demand ≥ approved factor for that mode, with time, temperature and manufacturing scatter included. No strength factor verified yet.
