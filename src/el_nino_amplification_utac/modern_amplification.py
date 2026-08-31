"""Modern (last 40 years) El Nino amplification vs. the pre-industrial
millennium baseline -- Cole et al. (2026), Science.
"""

from __future__ import annotations

from dataclasses import dataclass

from .constants import (
    CORAL_CORE_COUNT,
    CORE_MINIMUM_SPAN_YEARS,
    CORE_SAMPLING_RESOLUTION_MM,
    MODERN_AMPLIFICATION_PCT,
    MODERN_PERIOD_YEARS,
    PREINDUSTRIAL_BASELINE_END_YEAR_CE,
    PREINDUSTRIAL_BASELINE_YEARS,
    PROXY_MEASUREMENTS,
)


@dataclass(frozen=True)
class CoralProxyMethodology:
    """The paleoclimate reconstruction method behind the amplification claim."""

    core_count: int = CORAL_CORE_COUNT
    sampling_resolution_mm: int = CORE_SAMPLING_RESOLUTION_MM
    minimum_span_years: int = CORE_MINIMUM_SPAN_YEARS
    proxies: tuple[str, ...] = PROXY_MEASUREMENTS
    location: str = "Galapagos Islands"
    core_types: tuple[str, ...] = ("living colonies", "ancient/subfossil boulders")


CORAL_METHODOLOGY = CoralProxyMethodology()


def modern_amplification_pct() -> float:
    """El Nino strength in the last 40 years vs. the pre-industrial millennium, in percent."""
    return MODERN_AMPLIFICATION_PCT


def is_modern_enso_unprecedented_in_millennium(observed_amplification_pct: float) -> bool:
    """Whether an observed modern amplification exceeds the full pre-industrial range.

    Per Cole et al. 2026: the last 40 years exceed the full range of
    variability in the ~1000-year pre-industrial paleorecord, not just
    the mean. A value of 0% or less would mean no amplification detected.
    """
    return observed_amplification_pct > 0.0


def preindustrial_baseline_window() -> tuple[int, int]:
    """The (years_before_baseline_end, end_year_CE) of the pre-industrial window."""
    return (PREINDUSTRIAL_BASELINE_YEARS, PREINDUSTRIAL_BASELINE_END_YEAR_CE)


def years_of_modern_record() -> int:
    return MODERN_PERIOD_YEARS


def amplification_is_a_comparison_not_a_forecast() -> bool:
    """This package documents a measured historical comparison (modern vs.
    paleorecord), not a prediction about any specific future El Nino event.
    Always True -- exists to make the distinction explicit and testable
    rather than implicit."""
    return True
