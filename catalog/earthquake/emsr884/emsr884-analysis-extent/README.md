# EMSR884 Earthquake in Venezuela: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR884](https://mapping.emergency.copernicus.eu/activations/EMSR884/), Earthquake in Venezuela (Earthquake, Venezuela; event 2026-06-24, activated 2026-06-25): 448 features from 11 product package(s), AOI 00 Central Coastal Venezuela, 02 Caracas, 05 Santa Cruz, 06 Moron, 08 San Felipe, 12 Caraballeda. Rows by `source_layer`: notAnalysedA (386), imageFootprintA (52), areaOfInterestA (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR884. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR884] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr884-analysis-extent.parquet` (GeoParquet), `emsr884-analysis-extent.pmtiles` (tiles, layer `emsr884-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (386), `imageFootprintA` (52), `areaOfInterestA` (10) |
| `product_type` | `GRM` (251), `GRA` (197) |
| `obj_type` | `Not Analysed` (386), `Image Footprint` (40), `Not Analysed - No data` (12), `<null>` (10) |
| `or_src_name` | `Not Applicable` (249), `Pleiades Neo` (70), `Legion` (69), `<null>` (42) |

## Provenance

From the EMS Rapid Mapping API record of EMSR884 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr884/emsr884-analysis-extent/collection.json).
