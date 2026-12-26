# EMSR797 Flood in northern Bosnia-Herzegovina: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR797](https://mapping.emergency.copernicus.eu/activations/EMSR797/), Flood in northern Bosnia-Herzegovina (Flood, Bosnia and Herzegovina): 18 features from 6 product package(s), AOI 01 Kotor Varos, 02 Stanari, 03 Teslic. Rows by `source_layer`: imageFootprintA (12), areaOfInterestA (6). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR797. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR797] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr797-analysis-extent.parquet` (GeoParquet), `emsr797-analysis-extent.pmtiles` (tiles, layer `emsr797-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (12), `areaOfInterestA` (6) |
| `product_type` | `DEL` (18) |
| `obj_type` | `Image Footprint` (12), `<null>` (6) |
| `or_src_name` | `<null>` (6), `Sentinel-2` (6), `COSMO-SkyMed` (3), `PAZ-1` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR797 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR797_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR797_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR797_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR797_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR797_AOI03_DEL_MONIT01_v1.zip`: AOI 03, Delineation, monitoring 1, version 1
- `EMSR797_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr797/emsr797-analysis-extent/collection.json).
