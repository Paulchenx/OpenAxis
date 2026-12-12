# How to contribute

Start with a reproducible question. Can you independently recover the shoulder moment? Does your motor provide more output torque at 60:1 or 90:1 when both run at 0.5 rad/s?

## Rights before submission

- Submit calculation code, tests and software documentation under [MIT](LICENSES/MIT.txt). This permits commercial use by everyone. Retain all applicable notices.
- For changes to the restricted design, read [personal use terms](LICENSES/Personal-Use.md) and explicitly accept the [design contribution agreement](LICENSES/Contributions.md) for your final changes before merge. Authors keep their rights. Commercial use by the project maintainer requires the additional grant described there.
- Separate software and design changes into different pull requests. For feedback alone, use Discussions or an issue. Do not post confidential files, production designs or third-party material without permission.
- To request commercial or redistribution permission, open a discussion describing the intended use without confidential information. An enquiry or silence does not grant permission.

## File classification

Update [the file map](LICENSES/files.csv) when adding, deleting or renaming files. Check it with `python tools/distribution.py`. Never submit production CAD, private firmware or commercial records to this public tree.

## Share a motor curve

1. Copy example_synthetic.csv to a new file. Replace every row with your own measured or redistributable data. Include speed_rad_s and torque_Nm in that order. Convert rpm by multiplying by 2π/60. Keep one positive rotation direction and sort by strictly increasing speed. Use a decimal point.
2. Document motor model, driver, supply voltage, current convention, control mode, temperature, duty, measurement method, uncertainty and provenance. Distinguish continuous, peak and pull-out curves. Use separate files for different conditions. Never substitute holding torque for running torque.
3. Include the command, expected result and limitations. A diagram without redistribution rights can be linked instead of copied. Exclude personal data and secrets.
4. Run python -m unittest -v from the root using Python 3.11 or later. Include a regression test for any changed calculation. CAD and rendering packages are optional and excluded from this test suite.

Useful contributions also include worked counterexamples, corrections to coordinate assumptions and independently measured mass centres. Report negative results too. Keep each change focused and describe what you actually checked. A local test result is distinct from a physical test or an independent replication.
