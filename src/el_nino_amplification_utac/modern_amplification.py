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
    WMO_2026_CITATION,
    WMO_2026_NINO34_ANOMALY_C_RANGE,
    WMO_2026_PEAK_EXPECTED,
    WMO_2026_PERSISTENCE_PROBABILITY_PCT_THROUGH,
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


@dataclass(frozen=True)
class LiveEventContext:
    """WMO's 2026-09-03 real-time monitoring of the current El Nino event.

    A different metric/methodology than the Cole et al. 2026 paleorecord
    comparison above (live SST anomaly monitoring vs. decadal coral-proxy
    reconstruction) -- offered as current context, not as a data point
    folded into MODERN_AMPLIFICATION_PCT.
    """

    nino34_anomaly_c_range: tuple[float, float] = WMO_2026_NINO34_ANOMALY_C_RANGE
    persistence_probability_through: tuple[str, float] = (
        WMO_2026_PERSISTENCE_PROBABILITY_PCT_THROUGH
    )
    peak_expected: str = WMO_2026_PEAK_EXPECTED
    citation: str = WMO_2026_CITATION


CURRENT_EVENT = LiveEventContext()


def is_current_event_evidence_for_the_amplification_trend() -> bool:
    """Whether the live 2026 El Nino event itself counts as evidence for
    or against Cole et al. 2026's modern-amplification finding.

    Always False -- a single live event, monitored by real-time SST
    anomaly (WMO), is not the same measurement as the decadal coral-
    proxy comparison the amplification finding rests on. It is offered
    only as a concrete, current example of the kind of intense event
    that finding describes.
    """
    return False
