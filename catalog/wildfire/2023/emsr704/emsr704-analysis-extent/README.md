# EMSR704 Wildfire in Valencia region, Spain: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR704](https://mapping.emergency.copernicus.eu/activations/EMSR704/), Wildfire in Valencia region, Spain (Wildfire, Spain): 67 features from 2 product package(s), AOI 01 Villalonga. Rows by `source_layer`: imageFootprintA (65), areaOfInterestA (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR704. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR704] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr704-analysis-extent.parquet` (GeoParquet), `emsr704-analysis-extent.pmtiles` (tiles, layer `emsr704-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (65), `areaOfInterestA` (2) |
| `product_type` | `DEL` (38), `GRA` (29) |
| `obj_type` | `Not Analysed` (59), `Image Footprint` (6), `<null>` (2) |
| `or_src_name` | `SPOT-6-7` (36), `SkySat` (25), `<null>` (2), `PlanetScope` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR704 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR704_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR704_AOI01_GRA_PRODUCT_v1.zip`: AOI 01, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-analysis-extent/collection.json).
