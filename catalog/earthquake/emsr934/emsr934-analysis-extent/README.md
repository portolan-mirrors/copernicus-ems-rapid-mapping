# EMSR934 Earthquake in Los Santos, Panama: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR934](https://mapping.emergency.copernicus.eu/activations/EMSR934/), Earthquake in Los Santos, Panama (Earthquake, Panama): 35 features from 5 product package(s), AOI 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras. Rows by `source_layer`: notAnalysedA (20), imageFootprintA (10), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR934. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR934] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr934-analysis-extent.parquet` (GeoParquet), `emsr934-analysis-extent.pmtiles` (tiles, layer `emsr934-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (20), `imageFootprintA` (10), `areaOfInterestA` (5) |
| `product_type` | `GRA` (35) |
| `obj_type` | `Not Analysed` (20), `Image Footprint` (10), `<null>` (5) |
| `or_src_name` | `Pleiades Neo` (24), `<null>` (5), `ESRI World Imagery` (3), `Pleiades-1A-1B` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR934 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR934_AOI03_GRA_PRODUCT_v1.zip`: AOI 03, Grading, first product, version 1
- `EMSR934_AOI05_GRA_PRODUCT_v1.zip`: AOI 05, Grading, first product, version 1
- `EMSR934_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR934_AOI08_GRA_MONIT01_v1.zip`: AOI 08, Grading, monitoring 1, version 1
- `EMSR934_AOI08_GRA_PRODUCT_v1.zip`: AOI 08, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-analysis-extent/collection.json).
