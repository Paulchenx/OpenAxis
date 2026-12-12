# OpenAxis | Options for review
12 December 2026 · Engineering judgements for small series and workshop fabrication. Costs and precision are relative hypotheses. No option selected.

## Budget gate

€500 maximum, €300 stretch. Assume one reproducible arm including tool, drives, power, wiring, load retention, guards, taxes and delivery. Keep test equipment, development scrap and existing PC/printer separately visible. No free inventory credit in the replication cost.

[BerryBase ACT range](https://www.berrybase.de/act-motor/) viewed during planning. Listed unit prices are snapshots, no stock or delivered quote guaranteed. Benchmark only, compatibility and torque unverified.

| Price sample | Quantity | €/item | € |
|---|---:|---:|---:|
| 23HS2430 | 2 | 25.90 | 51.80 |
| 17HS5425 | 4 | 11.90 | 47.60 |
| DM542 V2.0 | 6 | 39.90 | 239.40 |
| Subtotal | | | 338.80 |

This leaves €161.20 at the ceiling before any structure, safety or power. Keeping two DM542 and targeting four smaller drivers at €10 each gives €219.20 for drives. The €10 is a procurement target, with no verified thermal or current match. Cutting payload alone does not close the gap.

| Proposed spending limits, not quotations | € |
|---|---:|
| All six motors and drivers | 220 |
| Shafts, bearings, reducers, belts and hardware | 70 |
| Tubes, prints and tool | 40 |
| Supply, distribution, connectors and cables | 45 |
| Controller, limits and feedback | 25 |
| Protective measures and load retention | 60 |
| Delivery and contingency | 40 |
| Total | 500 |

With the same €280 remainder the benchmark reaches €618.80. Even the cheaper target has just €0.80 beyond the allocated contingency. No complete basket demonstrated. At €300 the benchmark already fails before mechanics. Obtain two price paths for critical parts and include minimum order quantities, failed prints per accepted part and local tax. If protection exceeds its allowance, revise other items or stop. Never delete protection to balance cost.

## Integrated concepts

| Concept | Cost / moving mass | Precision / load | Fabrication / service | Main hazard and decision |
|---|---|---|---|---|
| A · central stepper drivers, proximal motors, belt transfer, own planetary stages, tubes and printed shells | lowest candidate, low distal mass | compliance and missed steps, moderate load hypothesis | printable carriers, standard belts, tension adjustment | belt failure and loss of reference. First cost and stiffness study |
| B · closed-loop steppers, own cycloids with metal pins J2/J3, spring assist, light belt wrist, output sensing | medium–high, medium | potential high torque, eccentric errors and ripple | precision holes, replaceable discs, preload checks | stored energy, unbalanced empty arm. Compare one shoulder if A fails |
| C · distributed BLDC servos, commercial strain-wave reference, precision bearings and CAN | high, joint mass sensitive | high potential precision and torque density | difficult DIY flexspline, module replacement | drive faults, backdrive, heat. Reference unless priced within cap |

## Selection matrix

Each row describes expected trade-offs at comparable duty. Precision includes control timing for electronics. Load refers to mechanical capacity or computing/communication demand. Servo means a feedback system and can use a BLDC or stepper motor.

| Candidate | Cost / mass | Precision / load | Build / maintenance | Safety concern |
|---|---|---|---|---|
| Open-loop stepper | low / high | microsteps do not prove accuracy, torque falls with speed | simple driver, easy swap | undetected stall |
| Encoder stepper | medium / high | better motor tracking, gearbox errors remain | tune limits, inspect encoder | coupling loss invisible upstream |
| BLDC with custom drive | medium / low motor mass | needs commutation and low-speed tuning | high firmware effort, thermal tests | uncontrolled torque on sensor fault |
| Integrated servo | high / medium | specified loop and overload subject to datasheet | easy module swap, vendor dependency | verify brake and fault response |
| Planetary | low–medium / medium | cumulative backlash, unequal planet loading | concentric carriers, accessible gears | tooth/root failure |
| Cycloidal | medium / medium | high ratio, bearing loads and ripple | accurate eccentrics, inspect pins | jam or pin pull-out |
| Strain wave | high / compact | low backlash possible, elastic windup | flexspline fatigue hard to qualify | sudden loss of load path |
| Timing belt | low / low distal | modest ratio per stage, elastic | easy replacement, alignment needed | nip points, tooth jump |
| Spaced deep-groove pair | low / medium | moment via spacing, limited axial stiffness | simple seats, allow thermal float | seat creep and play |
| Opposed angular contacts | medium / medium | combined loads, preload sensitive | matched shoulders and shims | thermal binding |
| Crossed roller | high / compact | stiff under moments with rigid flange | tight flatness, replace unit | printed flange distortion |
| Central drives + step/direction | low / low distal | shared timer, longer power cables | accessible cabinet, EMC checks | broken signal, common failure |
| Local drives + CAN | medium / more distal | prioritised frames, budget jitter | node firmware, termination | stale setpoints, bus-off |
| RS-485 polling | low / light | schedule and CRC required | simple transceivers, custom retries | failed master or stuck node |
| USB serial host | low / light | host jitter, adequate for buffered goals | easy logging, cable retention | disconnect, no safety function |
| STM32 timer MCU | low / light | synchronous pulses if timer budget fits | toolchain and debug probe | watchdog and safe boot required |
| RP2040 PIO | low / light | deterministic pulse streams, verify queue depth | external CAN if needed | underrun response |
| Linux SBC + MCU | medium / extra power | planning separated from real-time execution | maintain two images | host crash must be contained |
| ROS 2 + MoveIt 2 | low licence cost / host RAM | planning, collision scene and integration | more dependencies, pin versions | stale scene and timing |
| Standalone planner + GUI | low / modest host | simpler deployment, own IK and limits tests | less middleware, more validation | independent bounds checking |

Provisional investigation order A then B. Compare delivered cost, measured mass moments, sustainable torque, bidirectional lost motion, service steps and fault behaviour against identical requirements. Any unmet safety or cost limit excludes a concept regardless of score. Keep a versioned joint description with SI units, frames, positive directions, hard/soft limits, calibration, inertia and tool offset as the proposed common source for CAD, simulation and software. GUI and digital twin must distinguish commanded from measured state. Neither host nor ordinary communication bus provides a safety function.
