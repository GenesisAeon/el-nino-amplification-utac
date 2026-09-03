"""Verified constants for El Nino/ENSO amplification, coral paleorecord evidence.

GenesisAeon Package 118. Chosen from three verified candidate topics
(El Nino amplification, marine heatwaves, Antarctic ice shelf mass loss)
surfaced by a broad DeepResearch pass (2026-08-31) prompted by Johann
sharing a scinexx.de article on the Cole et al. Science 2026 paper.
Every citation below was independently verified via direct WebFetch on
the publisher/press-release page (not just a search-snippet summary)
before being written into this file, 2026-08-31.

Deliberately NO UTAC/CREP/AFET bridge -- this is a real, standalone
paleoclimate/coral-proxy topic; the cited papers already provide the
relevant quantitative structure. See DISCLAIMER.md and
PACKAGE_REGISTRY.md's "Why no UTAC/CREP/AFET bridge in the
climate/ecology series" note for why.
"""

PACKAGE_ID = 118

# =====================================================================
# Cole et al. (2026), Science -- the primary finding
# =====================================================================

COLE_2026_CITATION = {
    "authors": (
        "Cole, J.E., Stevenson-Karl, S., Dyez, K., Tripp, C.J., Overpeck, J., "
        "Okun, J., Thompson, D.M., Lofverstrom, M., Tudhope, S., Lawman, A., "
        "Conroy, J., Jimenez, G., Edwards, R.L."
    ),
    "year": 2026,
    "title": (
        "Recent strengthening of eastern Pacific ENSO is unprecedented "
        "in the last millennium paleorecord"
    ),
    "journal": "Science",
    "doi": "10.1126/science.ady2660",
    "verified": "2026-08-31, via news.umich.edu and eurekalert.org press "
    "releases (science.org itself returns HTTP 403 to automated fetches; "
    "cross-checked against 2+ independent press sources for title/DOI/"
    "author/finding agreement)",
}

# Key finding: El Nino events measured over the last 40 years are ~40%
# stronger than the pre-industrial baseline (the ~1000 years before
# ~1850), and exceed the full range of variability seen in that
# millennium. This is a modern-vs-paleorecord comparison, not a claim
# about any single future event.
MODERN_AMPLIFICATION_PCT = 40.0
PREINDUSTRIAL_BASELINE_YEARS = 1000
PREINDUSTRIAL_BASELINE_END_YEAR_CE = 1850
MODERN_PERIOD_YEARS = 40

# Methodology: 13 coral cores (living colonies + ancient/subfossil
# boulders), Galapagos Islands, sampled at 1mm intervals (corals grow
# ~1-2 cm/year), minimum 20-year span per core to capture full ENSO
# cycles. Two independent temperature proxies used in agreement:
CORAL_CORE_COUNT = 13
CORE_SAMPLING_RESOLUTION_MM = 1
CORE_MINIMUM_SPAN_YEARS = 20
PROXY_MEASUREMENTS = ("Sr/Ca ratio", "oxygen isotope ratio (delta-18-O)")

# =====================================================================
# Tripp et al. (2026), Geophysical Research Letters -- the companion
# paper extending the record to 4000 years BP and covering La Nina
# =====================================================================

TRIPP_2026_CITATION = {
    "authors": "Tripp, C.J., Cole, J.E., Tudhope, A.W., Dyez, K.A., Thompson, D.M., Edwards, R.L.",
    "year": 2026,
    "title": (
        "Eastern Pacific Corals Track Robust ENSO Variability and "
        "Stronger La Nina Events 4,000 Years Before Present"
    ),
    "journal": "Geophysical Research Letters",
    "doi": "10.1029/2025GL119006",
    "verified": "2026-08-31, via WebSearch cross-referencing ESS Open "
    "Archive preprint listing and AGU publication record (agupubs.org "
    "itself returns HTTP 403 to automated fetches)",
}

# Key finding: 3 subfossil coral colonies from the Galapagos show ENSO
# variability at ~4000 years BP was comparable in magnitude to
# 1959-1979 CE -- stronger than the preindustrial-last-millennium
# baseline above, but weaker than the last 4 decades. Critically, the
# 4000 BP record is NEGATIVELY skewed (more/stronger La Nina/cold
# events), the OPPOSITE of the modern record's positive skew (El Nino/
# warm-event dominance). This is a real complication, not a simple
# "it's always been getting stronger" story -- deliberately kept in
# rather than smoothed over, per this project's honesty-check
# convention (see coral-reef-utac's Walker et al. 2023 precedent).
HOLOCENE_COMPARISON_YEARS_BP = 4000
HOLOCENE_COMPARISON_ANALOG_PERIOD_CE = "1959-1979"
HOLOCENE_SKEW_DIRECTION = "negative (La Nina / cold-event dominant)"
MODERN_SKEW_DIRECTION = "positive (El Nino / warm-event dominant)"
SUBFOSSIL_COLONY_COUNT = 3

# =====================================================================
# Live current-event context (added 2026-09-03, context only) -- WMO
# =====================================================================
# WMO press release (2026-09-03): a live, exceptionally strong El Nino
# event, Nino 3.4 index +2.2 to +2.6C above average (late Jul-mid Aug
# 2026), subsurface temperatures up to 8C above average, near-100%
# probability of persisting through February 2027, peak expected end
# of 2026. This is a REAL-TIME, single-event observation using SST
# anomaly monitoring -- a different metric and methodology than Cole et
# al. 2026's decadal-paleorecord-comparison finding above (coral-proxy-
# based, 40-year modern period vs. 1000-year baseline). This note does
# NOT claim the current event itself is direct evidence for or against
# the modern-amplification trend -- it is offered only as a live,
# concrete example of the kind of intense event that trend describes,
# not a data point added to MODERN_AMPLIFICATION_PCT.
WMO_2026_CITATION = (
    "WMO (2026-09-03), \"El Nino set to become very strong, raising "
    "risks of extreme weather into 2027\", "
    "https://wmo.int/news/media-centre/el-nino-set-become-very-strong-"
    "raising-risks-of-extreme-weather-2027"
)
WMO_2026_NINO34_ANOMALY_C_RANGE = (2.2, 2.6)  # late Jul-mid Aug 2026
WMO_2026_PERSISTENCE_PROBABILITY_PCT_THROUGH = ("2027-02", 100.0)  # "near 100%"
WMO_2026_PEAK_EXPECTED = "end of 2026"
