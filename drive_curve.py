# SPDX-License-Identifier: MIT
"""Screen J2 ratios at the SAME joint speed using a supplied motor curve."""
import argparse
import csv
import math
import sys
from bisect import bisect_left

from gearbox import compare


def read_curve(stream):
    reader = csv.reader(stream)
    if next(reader, None) != ["speed_rad_s", "torque_Nm"]:
        raise ValueError("Expected header speed_rad_s,torque_Nm")
    points = []
    for line, row in enumerate(reader, 2):
        if len(row) != 2:
            raise ValueError(f"Expected two fields on line {line}")
        x, y = map(float, row)
        if not (math.isfinite(x) and math.isfinite(y)) or min(x, y) < 0:
            raise ValueError(f"Invalid motor point on line {line}")
        if points and x <= points[-1][0]:
            raise ValueError("Motor speeds must increase strictly")
        points.append((x, y))
    if len(points) < 2:
        raise ValueError("Supply at least two points")
    return points


def interpolate(points, x):
    if not points[0][0] <= x <= points[-1][0]:
        return None
    k = bisect_left(points, x, key=lambda p: p[0])
    x1, y1 = points[k]
    if x == x1:
        return y1
    x0, y0 = points[k-1]
    return y0 + (y1-y0)*((x-x0)/(x1-x0))


def screen(points, ratio, output_speed, **options):
    if not math.isfinite(output_speed) or output_speed <= 0:
        raise ValueError("Choose a positive finite output speed")
    speed = output_speed * ratio
    torque = interpolate(points, speed)
    # Validate all inputs even if this ratio is outside the supplied curve.
    trial = compare(ratio, speed=speed, torque=torque or 0., **options)
    if torque is None:
        return [ratio, speed, None, None, trial["required_Nm"], None, "outside_curve"]
    status = "shortfall" if trial["margin_Nm"] < 0 else "nonnegative_margin"
    return [ratio, speed, torque, trial["available_Nm"], trial["required_Nm"],
            trial["margin_Nm"], status]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("curve", help="CSV file with speed_rad_s,torque_Nm")
    parser.add_argument("--ratios", nargs="+", type=float, default=[40, 60, 80, 90, 100, 150])
    parser.add_argument("--output-speed", type=float, default=.5, help="joint rad/s")
    parser.add_argument("--payload", type=float, default=.5, help="kg excluding tool")
    parser.add_argument("--efficiency", type=float, default=.7, help="total forward efficiency")
    parser.add_argument("--rotor", type=float, default=0., help="motor inertia kg m^2")
    parser.add_argument("--limit", type=float, help="output torque limit N m")
    args = vars(parser.parse_args())
    try:
        with open(args.pop("curve"), encoding="utf-8-sig", newline="") as stream:
            points = read_curve(stream)
        ratios = args.pop("ratios")
        results = [screen(points, r, **args) for r in ratios]
    except (OSError, ValueError, OverflowError, csv.Error) as error:
        parser.error(str(error))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("ratio motor_rad_s motor_Nm available_Nm required_Nm margin_Nm status".split())
    for row in results:
        writer.writerow([round(v, 7) if isinstance(v, float) else v for v in row])


if __name__ == "__main__":
    main()
