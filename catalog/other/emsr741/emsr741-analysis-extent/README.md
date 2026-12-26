# EMSR741 Oil Spill in Manila Bay, Philippines: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR741](https://mapping.emergency.copernicus.eu/activations/EMSR741/), Oil Spill in Manila Bay, Philippines (Other, Philippines): 16 features from 4 product package(s), AOI 01 Manila Bay. Rows by `source_layer`: imageFootprintA (12), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR741. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR741] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr741-analysis-extent.parquet` (GeoParquet), `emsr741-analysis-extent.pmtiles` (tiles, layer `emsr741-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (12), `areaOfInterestA` (4) |
| `product_type` | `DEL` (16) |
| `obj_type` | `Image Footprint` (8), `<null>` (4), `Not Analysed - No data` (3), `Not Analysed` (1) |
| `or_src_name` | `Sentinel-2` (4), `<null>` (4), `RADARSAT-2` (3), `TerraSAR-X` (2) |

## Provenance

From the EMS Rapid Mapping API record of EMSR741 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../README.md#provenance) and in `processing_notes`.

- `EMSR741_AOI01_DEL_MONIT01_v4.zip`: AOI 01, Delineation, monitoring 1, version 4
- `EMSR741_AOI01_DEL_MONIT02_v3.zip`: AOI 01, Delineation, monitoring 2, version 3
- `EMSR741_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR741_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr741/emsr741-analysis-extent/collection.json).
