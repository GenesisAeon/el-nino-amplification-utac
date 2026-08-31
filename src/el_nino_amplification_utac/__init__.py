"""el-nino-amplification-utac -- real coral-paleorecord evidence for El Nino/ENSO amplification.

GenesisAeon Package 118. Surfaced via a broad DeepResearch pass
(2026-08-31), prompted by a scinexx.de article on Cole et al. (2026,
Science): El Nino events over the last 40 years are ~40% stronger than
the pre-industrial (pre-~1850) millennium baseline, based on 13 Galapagos
coral cores (living + subfossil), Sr/Ca and oxygen-isotope proxies at
1mm resolution.

Deliberately includes a real complication (Tripp et al. 2026, GRL):
ENSO variability ~4000 years BP was real and substantial but La Nina
(cold-event) skewed -- the opposite polarity of today's El Nino-skewed
record. The paleorecord does not show a simple monotonic strengthening
trend; it shows the modern 40-year window as anomalous against the full
millennium range, with a documented, differently-shaped precedent
further back.

Deliberately NO UTAC/CREP/AFET bridge -- see DISCLAIMER.md.

All citations independently verified via direct WebFetch on
publisher/press-release pages, 2026-08-31.
"""

from .constants import (
    COLE_2026_CITATION,
    CORAL_CORE_COUNT,
    MODERN_AMPLIFICATION_PCT,
    PACKAGE_ID,
    TRIPP_2026_CITATION,
)
from .holocene_complication import (
    HOLOCENE_RECORD,
    HoloceneEnsoRecord,
    does_skew_direction_match_modern,
    is_holocene_enso_weaker_than_modern,
    regional_signal_is_spatially_uniform,
)
from .modern_amplification import (
    CORAL_METHODOLOGY,
    CoralProxyMethodology,
    amplification_is_a_comparison_not_a_forecast,
    is_modern_enso_unprecedented_in_millennium,
    modern_amplification_pct,
    preindustrial_baseline_window,
    years_of_modern_record,
)

__version__ = "1.0.1"

__all__ = [
    "COLE_2026_CITATION",
    "CORAL_CORE_COUNT",
    "CORAL_METHODOLOGY",
    "HOLOCENE_RECORD",
    "MODERN_AMPLIFICATION_PCT",
    "PACKAGE_ID",
    "TRIPP_2026_CITATION",
    "CoralProxyMethodology",
    "HoloceneEnsoRecord",
    "amplification_is_a_comparison_not_a_forecast",
    "does_skew_direction_match_modern",
    "is_holocene_enso_weaker_than_modern",
    "is_modern_enso_unprecedented_in_millennium",
    "modern_amplification_pct",
    "preindustrial_baseline_window",
    "regional_signal_is_spatially_uniform",
    "years_of_modern_record",
]
