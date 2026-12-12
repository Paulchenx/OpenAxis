# SPDX-License-Identifier: MIT
"""Reproduce the horizontal single-axis screening study in Feasibility.md."""
import argparse
import csv
import math
import sys

HEADER = ("payload_kg joint moving_kg axial_N transverse_N gravity_Nm "
          "inertia_kgm2 single_axis_Nm screening_Nm").split()
PAYLOADS = (0, 0.25, 0.5, 1, 2, 5)
# Rotation axis, pivot x in metres, first moving body index.
JOINTS = (("z", 0, 0), ("y", 0, 0), ("y", .26, 2),
          ("x", .4, 3), ("y", .5, 4), ("x", .53, 4))


def rows(payload):
    if not math.isfinite(payload) or payload < 0:
        raise ValueError("Payload must be finite and nonnegative")
    # Mass, x, lateral offset, rod length. SI throughout.
    bodies = ((.5, .13, 0, .26), (.55, .26, 0, 0), (.35, .38, 0, .24),
              (.45, .5, 0, 0), (.2, .56, 0, 0), (payload, .6, .02, 0))
    for number, (axis, pivot, first) in enumerate(JOINTS, 1):
        mass = gravity = inertia = 0.0
        for m, x, y, length in bodies[first:]:
            mass += m
            arm = {"z": 0, "y": x - pivot, "x": y}[axis]
            gravity += m * 9.81 * arm
            if axis != "x":
                inertia += m * ((x - pivot)**2 + length**2 / 12)
            if axis != "y":
                inertia += m * y**2
        axial = mass * 9.81 if axis == "z" else 0
        radial = 0 if axis == "z" else mass * 9.81
        demand = gravity + 2 * inertia
        values = (mass, axial, radial, gravity, inertia, demand, 1.5 * demand)
        yield [payload, f"J{number}", *(round(v, 7) for v in values)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--payload", type=float, help="payload in kg")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(HEADER)
    try:
        for p in PAYLOADS if args.payload is None else [args.payload]:
            writer.writerows(rows(p))
    except ValueError as error:
        parser.error(str(error))
