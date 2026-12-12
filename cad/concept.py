# SPDX-License-Identifier: MIT
"""OpenAxis silhouette study. Run with FreeCAD's Python in a new directory."""
from pathlib import Path
from math import sin, cos, radians, pi
import FreeCAD as App
import Part

V = App.Vector
Y, Z = V(0, 1, 0), V(0, 0, 1)
ALLOY, DARK, BLUE, EDGE, LIGHT = 'bcc9d5', '283442', '54b5eb', '67798b', 'e2edf5'


def direction(degrees):
    a = radians(degrees)
    return V(cos(a), 0, sin(a))


def build(upper=260., fore=240., shoulder=43., elbow=141., tool=214.):
    """Absolute inclinations in the XZ plane, lengths in mm. One static pose."""
    parts = []

    def add(name, shape, color):
        if not shape.isValid() or len(shape.Solids) != 1 or shape.Volume <= 0:
            raise ValueError(name)
        parts.append((name, shape, color))

    def drum(name, p, axis, r, a, b, color, bevel=0, trim=()):
        s = Part.makeCylinder(r, b-a, p+axis*a, axis)
        if bevel:
            s = s.makeFillet(bevel, [e for e in s.Edges if e.isClosed()])
        for cutter in trim:
            s = s.cut(cutter)
        add(name, s, color)
        return s

    def hub(name, p, radius, half):
        body = drum(name, p, Y, radius, -half, half, EDGE, 4)
        for side, sign in [('Front', -1), ('Rear', 1)]:
            n = Y*sign
            drum(name+side+'Seal', p, n, radius*.92, half, half+2, DARK, .6)
            drum(name+side+'Cap', p, n, radius*.89, half+2, half+8, BLUE, 2)
            drum(name+side+'Inset', p, n, radius*.59, half+8, half+8.6, '419bd2', .2)
            drum(name+side+'Disk', p, n, radius*.56, half+8.6, half+9, BLUE)
            for i in range(6):
                a = pi*i/3
                q = p+V(cos(a), 0, sin(a))*radius*.745
                drum(name+side+'Fastener'+str(i), q, n, radius*.043, half+8, half+8.4, DARK)
        return body

    base = V(0, 0, 0)
    s = V(0, 0, 111)
    u, f, t = map(direction, (shoulder, elbow, tool))
    e = s+u*upper
    w = e+f*fore
    drum('Mount', base, Z, 68, 0, 10, DARK, 2)
    drum('Foot', base, Z, 63, 10, 20, ALLOY, 2)
    drum('J1Turntable', base, Z, 51, 20, 42, EDGE, 3)
    drum('J1Index', base, Z, 51, 42, 46, BLUE, 1)
    h2 = hub('J2Shoulder', s, 47, 54)
    drum('J1Neck', base, Z, 43, 46, 111, EDGE, trim=(h2,))
    h3 = hub('J3Elbow', e, 40, 54)
    h5 = hub('J5Wrist', w-Y*23, 29, 32)
    for label, p, v, length, radius, start, end, a, b in [
        ('Upper', s+Y*22, u, upper, 25, 62, 55, h2, h3),
        ('Fore', e-Y*23, f, fore, 20, 54, 74, h3, h5)]:
        drum(label+'Root', p, v, radius+4, 0, start, EDGE, 2, (a,))
        drum(label+'Seal', p, v, radius+3, start, start+4, DARK, .7)
        drum(label+'Tube', p, v, radius, start+4, length-end-4, ALLOY, 1)
        drum(label+'Ring', p, v, radius+2, length-end-4, length-end, DARK, .8)
        if label == 'Fore':
            drum('J4Roll', p, v, 24, length-end, length-48, EDGE, 2)
            drum('J4Index', p, v, 23, length-48, length-45, BLUE)
            end = 45
        drum(label+'Socket', p, v, radius+4, length-end, length, EDGE, 2, (b,))
    p = w-Y*23
    drum('J6Carrier', p, t, 22, 0, 48, EDGE, 2, (h5,))
    drum('J6Seal', p, t, 21, 48, 52, DARK)
    drum('J6Spindle', p, t, 20, 52, 65, ALLOY, 1)
    flange = Part.makeCylinder(24, 8, p+t*65, t)
    for i in range(6):
        a = i*pi/3
        q = p+(Y*cos(a)+t.cross(Y)*sin(a))*17
        flange = flange.cut(Part.makeCylinder(2.2, 10, q+t*64, t))
    add('J6Flange', flange.cut(Part.makeCylinder(9, 10, p+t*64, t)), LIGHT)
    return parts


def export(parts):
    for i, (name, a, _) in enumerate(parts):
        for other, b, _ in parts[:i]:
            if a.BoundBox.intersect(b.BoundBox) and a.common(b).Volume > 1e-4:
                raise ValueError(f'Overlap between {name} and {other}')
    doc = App.newDocument('OpenAxis')
    for name, shape, color in parts:
        obj = doc.addObject('Part::Feature', name)
        obj.Shape = shape
        obj.addProperty('App::PropertyString', 'FinishHex', 'Concept')
        obj.FinishHex = color
        if App.GuiUp:
            obj.ViewObject.ShapeColor = tuple(int(color[i:i+2],16)/255 for i in (0,2,4))
    doc.recompute()
    doc.saveAs(str(Path('OpenAxis.FCStd').resolve()))
    Part.makeCompound([s for _, s, _ in parts]).exportStep('OpenAxis.step')
    check = Part.read('OpenAxis.step')
    if not check.isValid() or len(check.Solids) != len(parts):
        raise ValueError('STEP round-trip failed')
    print('Valid solids:', len(parts), 'Pair checks:', len(parts)*(len(parts)-1)//2)


if __name__ == '__main__':
    if any(Path(f).exists() for f in ('OpenAxis.FCStd', 'OpenAxis.step')):
        raise SystemExit('Use a clean output directory')
    export(build())
