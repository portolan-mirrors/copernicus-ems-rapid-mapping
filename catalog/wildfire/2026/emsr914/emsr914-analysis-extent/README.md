# EMSR914 Wildfire in Serbia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR914](https://mapping.emergency.copernicus.eu/activations/EMSR914/), Wildfire in Serbia (Wildfire, Serbia; event 2026-08-02, activated 2026-08-08): 6,256 features from 40 product package(s), AOI 01 Kraljevo-Maglic-Stolovi Mountain, 02 Kovin-Deliblato Sands, 03 Zajecar-Gabrovnica, 04 Lukovo. Rows by `source_layer`: notAnalysedA (6,136), imageFootprintA (80), areaOfInterestA (40). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR914. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR914] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr914-analysis-extent.parquet` (GeoParquet), `emsr914-analysis-extent.pmtiles` (tiles, layer `emsr914-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (6,136), `imageFootprintA` (80), `areaOfInterestA` (40) |
| `product_type` | `DEL` (6,231), `FEP` (16), `GRA` (9) |
| `obj_type` | `Not Analysed` (6,136), `Image Footprint` (79), `<null>` (40), `Not Analysed - No data` (1) |
| `or_src_name` | `Legion` (5,773), `SPOT-6-7` (385), `Sentinel-2` (52), `<null>` (40) |

## Provenance

From the EMS Rapid Mapping API record of EMSR914 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file). Not mirrored (the backend answered an error): `EMSR914_AOI01_GRA_PRODUCT_v2.zip`.

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr914/emsr914-analysis-extent/collection.json).
