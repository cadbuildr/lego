# Agent Guide for `cadbuildr-projects-lego`

LEGO-inspired assembly helpers and examples for CADbuildr projects

## Working in This Library

- Read [`SKILL.md`](SKILL.md) first for domain conventions, coordinate frames, mating interfaces, and usage recipes.
- **Package modules**: package modules.
- **Shared interfaces & reuse**: Expose vendor-neutral base classes, anchor coordinate frames (`+Z` outward face normal), and typed `Interface` / `@mate_rule` contracts so `vendor-*` catalogs and downstream CAD projects can subclass or mate parts without duplicating geometry. Reuse fasteners, bearings, bolt circles, and catalog primitives from `cadbuildr-stdlib`.
- **Part registration**: Register public parts with `@part(...)` so the CADbuildr Hub catalog indexes categories, parameters, and examples.
- **Documentation & hygiene**: Describe what the library provides and how to use it in the present tense. Never write changelog, migration, or genealogy notes or internal platform tooling references into descriptions, READMEs, skills, or docstrings.
- **Verification**: Run `uv run pytest` (or `python -m unittest`) and verify example `show()` views build cleanly without geometric interference before pushing or tagging a release.

## Package rules

- Keep LEGO dimensions and stud spacing constants centralized, each with its
  source.
- Place bricks with `StudInterface` (foundation anchors + RigidJoints): relative `on_top_of`/`beside`, or absolute grid cells via `place(brick, at=(n_x, n_y, n_z))` with a `grid_origin` for centering. Never translate assemblies by hand.
- Keep examples deterministic enough for snapshot and DAG checks.
- Minifigure sizes live in `MINIFIG` (`minifig.py`), derived from the brick
  module where they touch the grid (2 studs wide, feet on the stud pitch);
  limbs are posed through `PivotPin` / `PivotHole` connects, never rotated
  by hand; hands ride on the arms' `wrist` faces. A pose keeps one sole on
  the soles' plane and none below it (a leg swung under ~36 deg forward or
  ~50 deg back dips into the brick); `tests/test_minifig.py` checks it.
