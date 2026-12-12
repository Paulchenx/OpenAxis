# OpenAxis roadmap

[Live issue list](https://github.com/Paulchenx/OpenAxis/issues) · [Discuss a proposal](https://github.com/Paulchenx/OpenAxis/discussions)

| Stage | Evidence required to finish | State |
|---|---|---|
| Calculation baseline | Reproduce 36 reference rows and compare ratios at fixed joint speed | Available in the alpha |
| Shape study | Reopen the example STEP and inspect the six-axis envelope | Available in the alpha |
| Independent checks | Validate the elbow calculation and quantify wrist mass sensitivity | [J3](https://github.com/Paulchenx/OpenAxis/issues/2) · [Wrist](https://github.com/Paulchenx/OpenAxis/issues/3) |
| Drive selection | Traceable motor curve, joint mass budgets and complete delivered BOM within €500 | [Curve needed](https://github.com/Paulchenx/OpenAxis/issues/4) |
| Physical validation | Reviewed risk assessment, secured test fixture and repeatable thermal, holding and backlash tests | Blocked by drive selection |
| Arm integration | Verified clearances through motion, fault handling and measured workspace under load | Future work |

A physical build release requires an independently reproducible assembly and a measured payload versus reach map. No date or rated load has been set.
