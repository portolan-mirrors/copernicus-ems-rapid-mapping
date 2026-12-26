# EMSR681 Wildfire in Portugal: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR681](https://mapping.emergency.copernicus.eu/activations/EMSR681/), Wildfire in Portugal (Wildfire, Portugal; event 2023-08-04, activated 2023-08-05): 3 features from 1 product package(s), AOI 01 Carrascal. Rows by `source_layer`: imageFootprintA (2), areaOfInterestA (1). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR681. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR681] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr681-analysis-extent.parquet` (GeoParquet), `emsr681-analysis-extent.pmtiles` (tiles, layer `emsr681-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (2), `areaOfInterestA` (1) |
| `product_type` | `DEL` (3) |
| `obj_type` | `Image Footprint` (2), `<null>` (1) |
| `or_src_name` | `<null>` (1), `SPOT-6-7` (1), `Sentinel-2` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR681 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

The product packages of this file are listed in [AGENTS.md](AGENTS.md#products-in-this-file).

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr681/emsr681-analysis-extent/collection.json).
