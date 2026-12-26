# EMSR679 Wildfire in Thessaly region, Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR679](https://mapping.emergency.copernicus.eu/activations/EMSR679/), Wildfire in Thessaly region, Greece (Wildfire, Greece): 9 features from 3 product package(s), AOI 01 Agios Georgios Feron. Rows by `source_layer`: imageFootprintA (6), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR679. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR679] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr679-analysis-extent.parquet` (GeoParquet), `emsr679-analysis-extent.pmtiles` (tiles, layer `emsr679-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (6), `areaOfInterestA` (3) |
| `product_type` | `GRA` (4), `DEL` (3), `FEP` (2) |
| `obj_type` | `Image Footprint` (6), `<null>` (3) |
| `or_src_name` | `<null>` (3), `GeoEye-1` (3), `ESRI World Imagery` (2), `Sentinel-3` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR679 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR679_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR679_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR679_AOI01_GRA_PRODUCT_v2.zip`: AOI 01, Grading, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-analysis-extent/collection.json).
