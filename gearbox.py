# SPDX-License-Identifier: MIT
"""Compare reductions for J2 at one motor operating point. CSV to stdout."""
import argparse
import csv
import math
import sys

from load_cases import rows


def compare(ratio, torque=.6, speed=20., efficiency=.7, payload=.5,
            rotor=0., limit=None):
    """SI inputs. The load model uses 2 rad/s² and a 1.5 screening multiplier."""
    values = (ratio, torque, speed, efficiency, payload, rotor)
    if not all(map(math.isfinite, values)) or ratio < 1 or min(values) < 0:
        raise ValueError("Use finite nonnegative inputs and ratio >= 1")
    if not 0 < efficiency <= 1:
        raise ValueError("Efficiency must be in (0, 1]")
    if limit is not None and (not math.isfinite(limit) or limit <= 0):
        raise ValueError("Output limit must be finite and positive")

    required = list(rows(payload))[1][-1]
    # Accelerating the motor rotor consumes input torque before transmission.
    available = (torque - rotor * ratio * 2) * ratio * efficiency
    if limit is not None:
        available = min(available, limit)
    margin = available - required
    if not all(map(math.isfinite, (available, required, margin))):
        raise ValueError("Inputs exceed numerical range")
    return dict(ratio=ratio, output_rad_s=speed / ratio,
                available_Nm=available, required_Nm=required,
                margin_Nm=margin, limit_Nm=limit)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--ratios", nargs="+", type=float, default=[40, 60, 80, 90, 100, 150],
                        help="overall input/output speed ratios")
    parser.add_argument("--torque", type=float, default=.6, help="motor N m at specified speed")
    parser.add_argument("--speed", type=float, default=20., help="motor rad/s")
    parser.add_argument("--efficiency", type=float, default=.7, help="combined forward efficiency")
    parser.add_argument("--payload", type=float, default=.5, help="kg in addition to tool")
    parser.add_argument("--rotor", type=float, default=0., help="motor inertia in kg m²")
    parser.add_argument("--limit", type=float, help="applicable gearbox output limit in N m")
    args = vars(parser.parse_args())
    ratios = args.pop("ratios")
    try:
        results = [compare(r, **args) for r in ratios]
    except (ValueError, OverflowError) as error:
        parser.error(str(error))
    writer = csv.DictWriter(sys.stdout, fieldnames=results[0], lineterminator="\n")
    writer.writeheader()
    for result in results:
        writer.writerow({k: round(v, 7) if v is not None else "" for k, v in result.items()})


if __name__ == "__main__":
    main()
