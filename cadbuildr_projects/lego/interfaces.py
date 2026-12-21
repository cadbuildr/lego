"""LEGO interface types and mate rules.

Conventions (every anchor's +Z is the outward normal of its face):

* ``StudGrid(nx, ny, pitch)`` (top stud array of a brick/plate, +Z up) <->
  ``AntiStudTube(nx, ny, pitch)`` (underside anti-stud clutch tubes, +Z down):
  **rigid**, matching ``pitch`` (standard 8.0 mm); 4-fold clocking symmetry.
* ``TechnicPin(diameter, friction)`` (cylindrical Technic pin, +Z along pin
  axis) <-> ``TechnicHole(diameter)`` (Technic beam pinhole): **revolute**,
  matching ``diameter`` (standard 4.8 mm).
"""

from __future__ import annotations

from cadbuildr.foundation.interfaces import Interface, mate_rule

__all__ = [
    "AntiStudTube",
    "StudGrid",
    "TechnicHole",
    "TechnicPin",
]


class StudGrid(Interface):
    """Top stud array on a LEGO brick or plate (+Z out of the top face)."""

    PARAMS = ("nx", "ny", "pitch")
    ROLE = "male"
    CLOCK_SYMMETRY = 4


class AntiStudTube(Interface):
    """Underside anti-stud clutch tubes of a LEGO brick or plate (+Z down)."""

    PARAMS = ("nx", "ny", "pitch")
    ROLE = "female"
    CLOCK_SYMMETRY = 4


class TechnicPin(Interface):
    """Cylindrical LEGO Technic pin (+Z along the insertion axis)."""

    PARAMS = ("diameter", "friction")
    ROLE = "male"
    AXISYMMETRIC = True
    REVERSIBLE = True


class TechnicHole(Interface):
    """LEGO Technic beam pinhole (+Z along the bore axis)."""

    PARAMS = ("diameter",)
    ROLE = "female"
    AXISYMMETRIC = True
    REVERSIBLE = True


@mate_rule(StudGrid, AntiStudTube, equal=["pitch"])
def brick_on_studs(studs, tubes, ctx):
    """An anti-stud brick/plate clutched onto a stud grid of the same pitch."""
    return None


@mate_rule(TechnicPin, TechnicHole, joint="revolute", equal=["diameter"])
def technic_pin_in_hole(pin, hole, ctx):
    """A Technic pin seated in a Technic beam hole of the same diameter."""
    return None
