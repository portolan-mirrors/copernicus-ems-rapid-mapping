"""Shared constants and the polite HTTP client for the Copernicus EMS mirror.

The Rapid Mapping backend has an OpenAPI description
(https://mapping.emergency.copernicus.eu/static/cems_rapidmapping_openapi_specs.yaml)
but no stated rate limit, so every request goes through `get()`: one at a
time, at most one per second, with exponential backoff on errors.
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest" / "activations"

SLUG = "copernicus-ems-rapid-mapping"
REPO = f"https://github.com/portolan-mirrors/{SLUG}"
HOSTING = f"https://source.coop/portolan-mirrors/{SLUG}"
PUBLIC_BASE = f"https://data.source.coop/portolan-mirrors/{SLUG}"
CONTACT = "nissim@radiant.earth"

API = "https://rapidmapping.emergency.copernicus.eu/backend/dashboard-api"
LIST_URL = f"{API}/public-activations-info/"
DETAIL_URL = f"{API}/public-activations/?code={{code}}"
OPENAPI_URL = "https://mapping.emergency.copernicus.eu/static/cems_rapidmapping_openapi_specs.yaml"
PORTAL = "https://mapping.emergency.copernicus.eu/activations/"
ACTIVATION_PAGE = "https://mapping.emergency.copernicus.eu/activations/{code}/"
CITATION_PAGE = "https://mapping.emergency.copernicus.eu/about/citation-guidelines/"
REG_377 = "https://eur-lex.europa.eu/eli/reg/2014/377/oj"
REG_1159 = "https://eur-lex.europa.eu/eli/reg_del/2013/1159/oj"

USER_AGENT = f"portolan-mirror-{SLUG}/1.0 (+{REPO})"
MIN_INTERVAL = 1.05  # seconds between requests to the EMS hosts
_last = 0.0


def get(url: str, *, attempts: int = 6, timeout: int = 120) -> bytes:
    """GET one URL, at most one request per MIN_INTERVAL, with backoff."""
    global _last
    delay = 5.0
    for attempt in range(attempts):
        wait = _last + MIN_INTERVAL - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last = time.monotonic()
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            # 401 and 403 are a login wall or a restriction: never retried.
            if exc.code in (400, 401, 403, 404, 410):
                raise
            err = exc
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            err = exc
        if attempt == attempts - 1:
            raise err
        print(f"  retry {attempt + 1} in {delay:.0f}s: {url}: {err}", flush=True)
        time.sleep(delay)
        delay = min(delay * 2, 300)
    raise AssertionError("unreachable")


def get_json(url: str) -> dict:
    return json.loads(get(url))


# The publisher's credit lines, quoted from CITATION_PAGE ("How to cite
# Copernicus EMS On-Demand Mapping Products").
CREDIT_SERVICE = "Copernicus Emergency Management Service (© European Union, 2012-{year})"
CREDIT_ACTIVATION = "Copernicus Emergency Management Service (© {year} European Union), {code}"
CREDIT_PRODUCT = ("Copernicus Emergency Management Service (© {year} European Union), "
                  "[{code}] {aoi} (AOI{aoi_number:02d}): {product}")
TERMS_QUOTE = (
    "Under Copernicus and Commission Delegated Regulations [ Regulation (EU) No 377/2014 and "
    "Commission Delegated Regulation (EU) No 1159/2013 ] the information produced by the "
    "Copernicus Emergency Management Service shall be made available to the public on a full, "
    "open and free-of-charge basis. However, under exceptional circumstances, dissemination "
    "restrictions may be imposed for security reasons or for the protection of third party rights."
)
CREDIT_RULE_QUOTE = (
    "Whenever anyone communicates to the public or distributes Copernicus EMS information and/or "
    "data such as maps or geospatial data they are required to inform the recipients about the "
    "source of that information and/or data by using the following reference"
)

# Product types, quoted from the OpenAPI description ("FEP = First Estimate,
# DEL = Delineation, GRA = Grading, REF = Reference"). GRM appears in the API
# with no definition and no delivered product.
PRODUCT_TYPES = {
    "FEP": "First Estimate",
    "DEL": "Delineation",
    "GRA": "Grading",
    "REF": "Reference",
    # Not in the OpenAPI document's list; its packages hold groundMovementA.
    "GRM": "Ground movement",
}

# Hazard categories as the API names them, and the directory each gets.
CATEGORY_DIRS = {
    "Flood": "flood",
    "Wildfire": "wildfire",
    "Storm": "storm",
    "Earthquake": "earthquake",
    "Mass movement": "mass-movement",
    "Volcanic activity": "volcanic-activity",
    "Industrial accident": "industrial-accident",
    "Transport accident": "transport-accident",
    "Humanitarian": "humanitarian",
    "Other": "other",
}
# A category with this many activations or more is grouped by year
# (PORTO-CORE-078). These held 20 or more at the first build.
YEAR_GROUP_MIN = 20
YEAR_GROUPED = {"Flood", "Wildfire", "Storm"}
