"""Tests for mission.health.status()."""
import pytest

from mission.health import status

# Healthy baseline for each reading; tests override one at a time.
GOOD = dict(fuel_pct=80, oxygen_pct=80, power_kw=8)

# (field, warn limit, critical limit)
LIMITS = [
    ("fuel_pct", 30, 15),
    ("oxygen_pct", 40, 20),
    ("power_kw", 4, 2),
]


def run(**overrides):
    return status(**{**GOOD, **overrides})


def test_all_healthy_is_ok():
    assert run() == "OK"


@pytest.mark.parametrize("field,warn,crit", LIMITS)
def test_just_below_warn_limit_is_warn(field, warn, crit):
    assert run(**{field: warn - 0.1}) == "WARN"


@pytest.mark.parametrize("field,warn,crit", LIMITS)
def test_exactly_at_warn_limit_is_ok(field, warn, crit):
    assert run(**{field: warn}) == "OK"


@pytest.mark.parametrize("field,warn,crit", LIMITS)
def test_just_below_critical_limit_is_critical(field, warn, crit):
    assert run(**{field: crit - 0.1}) == "CRITICAL"


@pytest.mark.parametrize("field,warn,crit", LIMITS)
def test_exactly_at_critical_limit_is_warn(field, warn, crit):
    assert run(**{field: crit}) == "WARN"


@pytest.mark.parametrize("field,warn,crit", LIMITS)
def test_mid_warn_band_is_warn(field, warn, crit):
    assert run(**{field: (warn + crit) / 2}) == "WARN"


def test_critical_beats_warn_when_mixed():
    assert run(fuel_pct=20, oxygen_pct=10) == "CRITICAL"


def test_zero_readings_are_critical():
    assert status(0, 0, 0) == "CRITICAL"
