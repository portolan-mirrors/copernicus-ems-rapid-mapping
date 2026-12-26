# EMSR843 Flood in Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR843](https://mapping.emergency.copernicus.eu/activations/EMSR843/), Flood in Italy (Flood, Italy; event 2025-09-22, activated 2025-09-22): 88 features from 3 product package(s), AOI 01 Seveso, 02 Blevio. Rows by `source_layer`: notAnalysedA (79), imageFootprintA (6), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR843. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR843] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr843-analysis-extent.parquet` (GeoParquet), `emsr843-analysis-extent.pmtiles` (tiles, layer `emsr843-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (79), `imageFootprintA` (6), `areaOfInterestA` (3) |
| `product_type` | `DEL` (85), `GRA` (3) |
| `obj_type` | `Not Analysed` (79), `Image Footprint` (6), `<null>` (3) |
| `or_src_name` | `SPOT-6-7` (71), `WorldView-2` (10), `<null>` (3), `ESRI World Imagery` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR843 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr843/emsr843-analysis-extent/collection.json).
