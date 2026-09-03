from __future__ import annotations

from el_nino_amplification_utac import (
    COLE_2026_CITATION,
    CORAL_METHODOLOGY,
    CURRENT_EVENT,
    HOLOCENE_RECORD,
    PACKAGE_ID,
    TRIPP_2026_CITATION,
    __version__,
    amplification_is_a_comparison_not_a_forecast,
    does_skew_direction_match_modern,
    is_current_event_evidence_for_the_amplification_trend,
    is_holocene_enso_weaker_than_modern,
    is_modern_enso_unprecedented_in_millennium,
    modern_amplification_pct,
    preindustrial_baseline_window,
    regional_signal_is_spatially_uniform,
    years_of_modern_record,
)


def test_version() -> None:
    assert __version__ == "1.1.0"


def test_package_id() -> None:
    assert PACKAGE_ID == 118


def test_citations_have_dois() -> None:
    assert COLE_2026_CITATION["doi"] == "10.1126/science.ady2660"
    assert TRIPP_2026_CITATION["doi"] == "10.1029/2025GL119006"


def test_modern_amplification_is_positive_and_bounded() -> None:
    pct = modern_amplification_pct()
    assert 0.0 < pct < 200.0  # sanity bound, not a tight tolerance


def test_amplification_detection_logic() -> None:
    assert is_modern_enso_unprecedented_in_millennium(modern_amplification_pct()) is True
    assert is_modern_enso_unprecedented_in_millennium(0.0) is False
    assert is_modern_enso_unprecedented_in_millennium(-5.0) is False


def test_preindustrial_baseline_window() -> None:
    years, end_year = preindustrial_baseline_window()
    assert years == 1000
    assert end_year == 1850


def test_modern_record_length() -> None:
    assert years_of_modern_record() == 40


def test_coral_methodology_matches_verified_paper() -> None:
    assert CORAL_METHODOLOGY.core_count == 13
    assert CORAL_METHODOLOGY.sampling_resolution_mm == 1
    assert "Sr/Ca ratio" in CORAL_METHODOLOGY.proxies
    assert "oxygen isotope ratio (delta-18-O)" in CORAL_METHODOLOGY.proxies


def test_holocene_complication_is_documented_honestly() -> None:
    assert is_holocene_enso_weaker_than_modern() is True
    # The key honesty-check: skew direction does NOT match modern.
    assert does_skew_direction_match_modern() is False
    assert HOLOCENE_RECORD.years_before_present == 4000
    assert HOLOCENE_RECORD.subfossil_colony_count == 3


def test_holocene_signal_is_not_claimed_uniform() -> None:
    assert regional_signal_is_spatially_uniform() is False


def test_comparison_not_forecast_flag() -> None:
    assert amplification_is_a_comparison_not_a_forecast() is True


def test_current_event_context_values() -> None:
    assert CURRENT_EVENT.nino34_anomaly_c_range == (2.2, 2.6)
    assert CURRENT_EVENT.peak_expected == "end of 2026"
    assert "wmo.int" in CURRENT_EVENT.citation


def test_current_event_is_not_folded_into_the_trend_finding() -> None:
    assert is_current_event_evidence_for_the_amplification_trend() is False
