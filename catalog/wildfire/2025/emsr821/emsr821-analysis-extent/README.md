# EMSR821 Wildfire in Peloponnese, Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR821](https://mapping.emergency.copernicus.eu/activations/EMSR821/), Wildfire in Peloponnese, Greece (Wildfire, Greece): 8 features from 2 product package(s), AOI 01 Aetos. Rows by `source_layer`: imageFootprintA (6), areaOfInterestA (2). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR821. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR821] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr821-analysis-extent.parquet` (GeoParquet), `emsr821-analysis-extent.pmtiles` (tiles, layer `emsr821-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (6), `areaOfInterestA` (2) |
| `product_type` | `DEL` (8) |
| `obj_type` | `Image Footprint` (4), `Not Analysed - No data` (2), `<null>` (2) |
| `or_src_name` | `Sentinel-2` (2), `Not Applicable` (2), `<null>` (2), `GeoEye-1` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR821 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR821_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR821_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr821/emsr821-analysis-extent/collection.json).
