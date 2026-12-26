# EMSR814 Earthquake in Guatemala: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR814](https://mapping.emergency.copernicus.eu/activations/EMSR814/), Earthquake in Guatemala (Earthquake, Guatemala): 73 features from 7 product package(s), AOI 03 Santa maria de Jesus, 11 Amatitlan, 12 Palin, 14 Volcan de Agua, 15 Santa maria de Jesus East. Rows by `source_layer`: notAnalysedA (41), imageFootprintA (25), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR814. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR814] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr814-analysis-extent.parquet` (GeoParquet), `emsr814-analysis-extent.pmtiles` (tiles, layer `emsr814-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (41), `imageFootprintA` (25), `areaOfInterestA` (7) |
| `product_type` | `GRA` (73) |
| `obj_type` | `Not Analysed` (41), `Image Footprint` (23), `<null>` (7), `Not Analysed - No data` (2) |
| `or_src_name` | `Pleiades Neo` (46), `WorldView-2` (11), `<null>` (7), `Pleiades-1A-1B` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR814 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR814_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR814_AOI11_GRA_MONIT02_v1.zip`: AOI 11, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_MONIT01_v1.zip`: AOI 12, Grading, monitoring 1, version 1
- `EMSR814_AOI12_GRA_MONIT02_v1.zip`: AOI 12, Grading, monitoring 2, version 1
- `EMSR814_AOI12_GRA_PRODUCT_v2.zip`: AOI 12, Grading, first product, version 2
- `EMSR814_AOI14_GRA_PRODUCT_v1.zip`: AOI 14, Grading, first product, version 1
- `EMSR814_AOI15_GRA_PRODUCT_v1.zip`: AOI 15, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-analysis-extent/collection.json).
