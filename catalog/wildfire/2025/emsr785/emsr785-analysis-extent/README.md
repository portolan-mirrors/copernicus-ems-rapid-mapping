# EMSR785 Wildfire in Amsterdam Island, France: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR785](https://mapping.emergency.copernicus.eu/activations/EMSR785/), Wildfire in Amsterdam Island, France (Wildfire, France): 3,249 features from 9 product package(s), AOI 01 Amsterdam Island. Rows by `source_layer`: imageFootprintA (3,240), areaOfInterestA (9). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR785. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR785] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr785-analysis-extent.parquet` (GeoParquet), `emsr785-analysis-extent.pmtiles` (tiles, layer `emsr785-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (3,240), `areaOfInterestA` (9) |
| `product_type` | `DEL` (3,249) |
| `obj_type` | `Not Analysed` (3,222), `Image Footprint` (18), `<null>` (9) |
| `or_src_name` | `Pleiades-1A-1B` (2,028), `GeoEye-1` (798), `WorldView-2` (414), `<null>` (9) |

## Provenance

From the EMS Rapid Mapping API record of EMSR785 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR785_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR785_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR785_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR785_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR785_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR785_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR785_AOI01_DEL_MONIT07_v1.zip`: AOI 01, Delineation, monitoring 7, version 1
- `EMSR785_AOI01_DEL_MONIT08_v1.zip`: AOI 01, Delineation, monitoring 8, version 1
- `EMSR785_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr785/emsr785-analysis-extent/collection.json).
