# How to contribute

Start with a reproducible question. Can you independently recover the shoulder moment? Does your motor provide more output torque at 60:1 or 90:1 when both run at 0.5 rad/s?

## Share a motor curve

1. Copy example_synthetic.csv to a new file. Replace every row with your own measured or redistributable data. Include speed_rad_s and torque_Nm in that order. Convert rpm by multiplying by 2π/60. Keep one positive rotation direction and sort by strictly increasing speed. Use a decimal point.
2. Document motor model, driver, supply voltage, current convention, control mode, temperature, duty, measurement method, uncertainty and provenance. Distinguish continuous, peak and pull-out curves. Use separate files for different conditions. Never substitute holding torque for running torque.
3. Include the command, expected result and limitations. A diagram without redistribution rights can be linked instead of copied. Exclude personal data and secrets.
4. Run python -m unittest -v from the root using Python 3.11 or later. Include a regression test for any changed calculation. CAD and rendering packages are optional and excluded from this test suite.

Useful contributions also include worked counterexamples, corrections to coordinate assumptions and independently measured mass centres. Report negative results too. Keep each change focused and describe what you actually checked. A local test result is distinct from a physical test or an independent replication.
