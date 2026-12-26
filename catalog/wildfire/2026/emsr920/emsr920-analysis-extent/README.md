# EMSR920 Wildfire in Huertgen Forest, Germany and Belgium: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR920](https://mapping.emergency.copernicus.eu/activations/EMSR920/), Wildfire in Huertgen Forest, Germany and Belgium (Wildfire, Germany, Belgium; event 2026-08-13, activated 2026-08-14): 300 features from 11 product package(s), AOI 01 Huertgen Forest, 02 Langenfeld, 03 Hautes - Fagnes. Rows by `source_layer`: notAnalysedA (263), imageFootprintA (26), areaOfInterestA (11). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR920. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR920] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr920-analysis-extent.parquet` (GeoParquet), `emsr920-analysis-extent.pmtiles` (tiles, layer `emsr920-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (263), `imageFootprintA` (26), `areaOfInterestA` (11) |
| `product_type` | `DEL` (290), `GRA` (10) |
| `obj_type` | `Not Analysed` (263), `Image Footprint` (22), `<null>` (11), `Not Analysed - No data` (4) |
| `or_src_name` | `SPOT-6-7` (138), `Sentinel-2` (134), `<null>` (20), `GeoSat-2` (4) |

## Provenance

From the EMS Rapid Mapping API record of EMSR920 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr920/emsr920-analysis-extent/collection.json).
