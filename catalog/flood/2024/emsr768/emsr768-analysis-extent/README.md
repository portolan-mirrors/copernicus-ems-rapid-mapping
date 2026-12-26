# EMSR768 Flood in Croatia and Slovenia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR768](https://mapping.emergency.copernicus.eu/activations/EMSR768/), Flood in Croatia and Slovenia (Flood, Slovenia, Croatia): 29 features from 7 product package(s), AOI 01 Petrinja, 02 Karlovac. Rows by `source_layer`: imageFootprintA (22), areaOfInterestA (7). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR768. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR768] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr768-analysis-extent.parquet` (GeoParquet), `emsr768-analysis-extent.pmtiles` (tiles, layer `emsr768-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (22), `areaOfInterestA` (7) |
| `product_type` | `DEL` (29) |
| `obj_type` | `Image Footprint` (15), `Not Analysed - No data` (7), `<null>` (7) |
| `or_src_name` | `COSMO-SkyMed` (7), `<null>` (7), `Sentinel-2` (7), `COSMO-SkyMed Second Generation` (6) |

## Provenance

From the EMS Rapid Mapping API record of EMSR768 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR768_AOI01_DEL_MONIT01_v2.zip`: AOI 01, Delineation, monitoring 1, version 2
- `EMSR768_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR768_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR768_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR768_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR768_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR768_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr768/emsr768-analysis-extent/collection.json).
