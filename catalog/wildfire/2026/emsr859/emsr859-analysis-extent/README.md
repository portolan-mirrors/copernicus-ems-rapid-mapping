# EMSR859 Wildfires in the Biobio and Nuble Regions, Chile: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR859](https://mapping.emergency.copernicus.eu/activations/EMSR859/), Wildfires in the Biobio and Nuble Regions, Chile (Wildfire, Chile; event 2026-01-16, activated 2026-01-21): 192 features from 14 product package(s), AOI 01 San Rosendo, 02 Chiguaihue, 03 Santa Barbara, 04 Conception. Rows by `source_layer`: notAnalysedA (142), imageFootprintA (36), areaOfInterestA (14). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR859. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR859] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr859-analysis-extent.parquet` (GeoParquet), `emsr859-analysis-extent.pmtiles` (tiles, layer `emsr859-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (142), `imageFootprintA` (36), `areaOfInterestA` (14) |
| `product_type` | `GRA` (150), `DEL` (42) |
| `obj_type` | `Not Analysed` (142), `Image Footprint` (30), `<null>` (14), `Not Analysed - No data` (6) |
| `or_src_name` | `SPOT-6-7` (137), `PlanetScope` (16), `<null>` (14), `Sentinel-2` (11) |

## Provenance

From the EMS Rapid Mapping API record of EMSR859 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr859/emsr859-analysis-extent/collection.json).
