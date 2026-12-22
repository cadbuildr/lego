# cadbuildr-projects-lego

Build LEGO-compatible bricks, minifigures and brick scenes as Python CAD, snapped together stud by stud.

Try it in your browser: [cadbuildr--cadbuildr-projects-lego.cadbuildr.io](https://cadbuildr--cadbuildr-projects-lego.cadbuildr.io).

## Install

```bash
pip install "cadbuildr-projects-lego @ git+https://github.com/cadbuildr/cadbuildr-projects-lego.git"
```

## Example

```python
from cadbuildr.foundation import Assembly, show
from cadbuildr_projects.lego import MINIFIG_POSES, LegoBrick, Minifig, StudInterface

scene = Assembly()
studs = StudInterface(scene)
brick = studs.ground(LegoBrick(4, 2, color="bright_green"))
studs.on_top_of(Minifig(**MINIFIG_POSES["wave"]), of=brick, at=(0, 0.5))
show(scene)
```

## What's included

- **Bricks** (`LegoBrick`): studs on the 8 mm grid and an
  underside that clutches like the real part (hollow tubes on 2 x N bricks).
- **Placement** (`StudInterface`): stack bricks with `on_top_of` / `beside`,
  or put them on absolute grid cells with `place(brick, at=(x, y, z))`.
- **Minifigures** (`Minifig`, `MINIFIG_POSES`): legs, torso, arms, C-clip
  hands and head, posed by joint angles (`stand`, `wave`, `march`), standing
  on studs like any brick.
- **Builds** (`LegoRow`, `LegoFort`, `MatrixLegoArt`): rows, a fort, and
  pixel art from a colour matrix.

## Learn more

- [`examples/fort.py`](examples/fort.py): a small fort of bricks
- [`examples/minifig_on_brick.py`](examples/minifig_on_brick.py): a minifigure waving on a 2x4
- [`examples/minifig_marching.py`](examples/minifig_marching.py): a second pose
- Related: [cadbuildr-stdlib](https://hub.cadbuildr.com/projects/cadbuildr/stdlib)

## Sources and limits

Brick dimensions come from the LUGNET reference, cited in
[`cadbuildr_projects/lego/constants.py`](cadbuildr_projects/lego/constants.py).
The pins under 1 x N bricks are not modelled by default (their diameter is
unpublished; pass `pin_diameter`). LEGO is a trademark of the LEGO Group,
which does not sponsor or endorse this project.
