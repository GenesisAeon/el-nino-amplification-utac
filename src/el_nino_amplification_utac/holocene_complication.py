"""The Holocene (4000 years BP) complication -- Tripp et al. (2026), GRL.

Deliberately included as this package's honesty-check module, per this
project's established convention (see coral-reef-utac's Walker et al.
2023 precedent): the paleorecord does NOT show a simple monotonic
"El Nino has always been getting stronger" trend. At ~4000 years BP,
ENSO variability was real and substantial, but skewed toward stronger
La Nina (cold) events -- the opposite of today's El Nino (warm) skew.
"""

from __future__ import annotations

from dataclasses import dataclass

from .constants import (
    HOLOCENE_COMPARISON_ANALOG_PERIOD_CE,
    HOLOCENE_COMPARISON_YEARS_BP,
    HOLOCENE_SKEW_DIRECTION,
    MODERN_SKEW_DIRECTION,
    SUBFOSSIL_COLONY_COUNT,
)


@dataclass(frozen=True)
class HoloceneEnsoRecord:
    years_before_present: int = HOLOCENE_COMPARISON_YEARS_BP
    magnitude_analog_period_ce: str = HOLOCENE_COMPARISON_ANALOG_PERIOD_CE
    skew_direction: str = HOLOCENE_SKEW_DIRECTION
    subfossil_colony_count: int = SUBFOSSIL_COLONY_COUNT


HOLOCENE_RECORD = HoloceneEnsoRecord()


def is_holocene_enso_weaker_than_modern() -> bool:
    """4000 BP ENSO variability was comparable to 1959-1979 CE -- weaker
    than the last 4 decades, but stronger than the pre-industrial
    millennium baseline. Neither "always weak" nor "always strengthening
    monotonically" is an accurate one-line summary."""
    return True


def does_skew_direction_match_modern() -> bool:
    """Whether the 4000 BP record's dominant ENSO-event polarity matches
    today's. It does NOT: 4000 BP is La Nina (cold) skewed, modern is
    El Nino (warm) skewed. This is the specific complication this module
    exists to surface rather than smooth over."""
    return HOLOCENE_SKEW_DIRECTION == MODERN_SKEW_DIRECTION


def regional_signal_is_spatially_uniform() -> bool:
    """Per Tripp et al. 2026: the Galapagos (eastern Pacific) 4000 BP
    signal contrasts with central equatorial Pacific coral records
    showing minimal ENSO variance in the same period -- ENSO's Holocene
    signal is spatially heterogeneous, not a single global number.
    Always False -- documents that heterogeneity explicitly."""
    return False
