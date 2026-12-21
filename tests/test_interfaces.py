"""Tests for cadbuildr_projects.lego typed Interface subclasses and @mate_rule contracts."""

import pytest

from cadbuildr.foundation import Assembly, Extrusion, Part, Point, Rectangle, Sketch, make_anchor
from cadbuildr.foundation.interfaces import IncompatibleInterfaces, find_rule
from cadbuildr.foundation.math_utils import tf_relative_to_frame
from cadbuildr_projects.lego import (
    AntiStudTube,
    LEGO_DIMENSIONS,
    LegoBrick,
    Plate,
    StudGrid,
    TechnicHole,
    TechnicPin,
)


def _dummy_part(iface, anchor_name: str, z_axis=(0, 0, 1)) -> Part:
    p = Part()
    sk = Sketch(p.xy())
    p.add_operation(Extrusion(Rectangle.from_center_and_sides(Point(sk, 0, 0), 8, 8), 2))
    p.add_interface(iface, make_anchor(anchor_name, (0, 0, 0), z_axis=z_axis))
    return p


def test_rules_registered():
    assert find_rule("StudGrid", "AntiStudTube") is not None
    assert find_rule("TechnicPin", "TechnicHole") is not None


def test_brick_connect_stud_grid_to_anti_stud_tube():
    base = LegoBrick(4, 2)
    top = Plate(2, 2, short_height=True)

    asm = Assembly()
    asm.ground(base)
    asm.connect(top.interface("bottom"), base.interface("top"))
    assert len(asm.joints) == 1
    assert type(asm.joints[0]).__name__ == "RigidJoint"

    t_top, _ = tf_relative_to_frame(top.frame, asm.frame)
    assert t_top == pytest.approx([0.0, 0.0, LEGO_DIMENSIONS.brick_height])


def test_stud_grid_pitch_mismatch_rejected():
    duplo = _dummy_part(StudGrid(nx=2, ny=2, pitch=16.0), "top")
    brick = LegoBrick(2, 2)

    asm = Assembly()
    asm.ground(duplo)
    with pytest.raises(IncompatibleInterfaces):
        asm.connect(brick.interface("bottom"), duplo.interface("top"))


def test_technic_pin_to_hole():
    beam = _dummy_part(TechnicHole(diameter=4.8), "hole")
    pin_ok = _dummy_part(TechnicPin(diameter=4.8, friction=True), "pin", z_axis=(0, 0, -1))
    pin_bad = _dummy_part(TechnicPin(diameter=6.0, friction=False), "pin", z_axis=(0, 0, -1))

    asm = Assembly()
    asm.ground(beam)
    asm.connect(pin_ok.interface("pin"), beam.interface("hole"))
    assert len(asm.joints) == 1
    assert type(asm.joints[0]).__name__ == "RevoluteJoint"

    asm_bad = Assembly()
    asm_bad.ground(beam)
    with pytest.raises(IncompatibleInterfaces):
        asm_bad.connect(pin_bad.interface("pin"), beam.interface("hole"))
