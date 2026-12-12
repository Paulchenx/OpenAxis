# SPDX-License-Identifier: MIT
"""Check the tracked file map. With --out DIR, package only committed public files."""
import argparse
import csv
import hashlib
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.2.0-alpha.2"
BASE = "https://github.com/Paulchenx/OpenAxis/releases/download/v" + VERSION + "/"
LABELS = {"MIT", "Design", "Mixed", "Reserved", "Policy"}
CALC = """OpenAxis calculation tools | MIT
Use Python 3.11 or later in this directory.

python -m unittest -v
python load_cases.py --payload 0.5
python drive_curve.py example_synthetic.csv --ratios 40 60 90 150

The example curve is synthetic. Read Feasibility.md for assumptions.
Keep the MIT notice in LICENSE. No design files are included.
"""
DESIGN = """OpenAxis example model | Personal use terms
Read LICENSE and LICENSES/Personal-Use.md before using these files.
Private non-commercial study, changes and personal builds are permitted.
Redistribution and business use require separate permission, subject to prior rights.
This is an untested exterior model, not a production design.

OpenAxis-Beispielmodell | Private Nutzung
Bitte zuerst LICENSES/DE.md und LICENSES/Personal-Use.md lesen.
Privates, nichtkommerzielles Lernen, Ändern und Nachbauen ist erlaubt.
Weitergabe und geschäftliche Nutzung erfordern grundsätzlich eine gesonderte
Erlaubnis. Bestehende Rechte bleiben erhalten. Keine Fertigungsfreigabe.

https://github.com/Paulchenx/OpenAxis/tree/v0.2.0-alpha.2/cad
"""


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def check():
    with (ROOT / "LICENSES/files.csv").open(encoding="utf-8-sig", newline="") as stream:
        entries = list(csv.DictReader(stream))
    labels = {row["path"]: row["scope"] for row in entries}
    paths = set(git("ls-files", "-z").decode().split("\0")) - {""}
    if set(labels) != paths or len(entries) != len(labels):
        raise SystemExit(f"Review missing, duplicate or untracked paths: {set(labels) ^ paths}")
    for path, scope in labels.items():
        if scope not in LABELS or not (ROOT / path).is_file():
            raise SystemExit(f"Invalid entry: {path}")
        if path.endswith((".FCStd", ".step")) and scope != "Design":
            raise SystemExit(f"Unexpected model licence: {path}")
        if path.endswith(".py") and scope == "MIT":
            if "SPDX-License-Identifier: MIT" not in (ROOT / path).read_text(encoding="utf-8-sig").splitlines()[0]:
                raise SystemExit(f"Missing MIT marker: {path}")
    page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    for kind in ("Tools", "CAD"):
        if BASE + filename(kind) not in page:
            raise SystemExit(f"Check website link for {kind}")
    print(f"Checked {len(paths)} tracked files")
    return labels


def filename(kind):
    return f"OpenAxis-{kind}-{VERSION}.zip"


def bundle(folder, kind, paths, note):
    target = folder / filename(kind)
    prefix = target.stem + "/"
    with ZipFile(target, "x", ZIP_DEFLATED) as z:
        z.writestr(prefix + "START.txt", note.encode("utf-8"))
        for dest, src in paths.items():
            z.writestr(prefix + dest, git("show", "HEAD:" + src))
    with ZipFile(target) as z:
        if z.testzip():
            raise SystemExit("Corrupt archive")
    print(hashlib.sha256(target.read_bytes()).hexdigest(), target.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    folder = parser.parse_args().out
    labels = check()
    if not folder:
        return
    if git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("Commit changes before packaging")
    scripts = {p: p for p in labels if "/" not in p and p.endswith((".py", ".csv"))}
    scripts.update({"LICENSE": "LICENSES/MIT.txt", "Feasibility.md": "Feasibility.md"})
    if any(labels[p] != "MIT" for p in scripts.values()):
        raise SystemExit("Non-MIT material in tools selection")
    models = {p: p for p in ("LICENSE", "LICENSES/Personal-Use.md", "LICENSES/DE.md",
                             "LICENSES/Contributions.md", "LICENSES/MIT.txt", "CONTRIBUTING.md",
                             "cad/OpenAxis.FCStd", "cad/OpenAxis.step", "cad/concept.png", "cad/NOTICE.txt")}
    folder.mkdir(parents=True, exist_ok=True)
    bundle(folder, "Tools", scripts, CALC)
    bundle(folder, "CAD", models, DESIGN)


if __name__ == "__main__":
    main()
