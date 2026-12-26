# EMSR705 Flood in Tuscany region, Italy: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR705](https://mapping.emergency.copernicus.eu/activations/EMSR705/), Flood in Tuscany region, Italy (Flood, Italy): 80 features from 10 product package(s), AOI 01 Prato, 02 Fucecchio, 03 Pontedera, 04 Quarrata, 06 Montemurlo, 08 Orentano. Rows by `source_layer`: imageFootprintA (70), areaOfInterestA (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR705. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR705] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr705-analysis-extent.parquet` (GeoParquet), `emsr705-analysis-extent.pmtiles` (tiles, layer `emsr705-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `AREA_KM2`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`. EMS publishes no meaning for `AREA_KM2`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (70), `areaOfInterestA` (10) |
| `product_type` | `GRA` (52), `DEL` (28) |
| `obj_type` | `Not Analysed` (46), `Image Footprint` (20), `<null>` (10), `Not Analysed - No data` (4) |
| `or_src_name` | `Pleiades-1A-1B` (48), `<null>` (10), `COSMO-SkyMed` (9), `ESRI World Imagery` (7) |

## Provenance

From the EMS Rapid Mapping API record of EMSR705 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR705_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR705_AOI02_DEL_MONIT01_v3.zip`: AOI 02, Delineation, monitoring 1, version 3
- `EMSR705_AOI02_DEL_PRODUCT_v3.zip`: AOI 02, Delineation, first product, version 3
- `EMSR705_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR705_AOI03_DEL_MONIT02_v3.zip`: AOI 03, Delineation, monitoring 2, version 3
- `EMSR705_AOI03_DEL_PRODUCT_v3.zip`: AOI 03, Delineation, first product, version 3
- `EMSR705_AOI04_GRA_PRODUCT_v1.zip`: AOI 04, Grading, first product, version 1
- `EMSR705_AOI06_GRA_PRODUCT_v2.zip`: AOI 06, Grading, first product, version 2
- `EMSR705_AOI08_DEL_MONIT01_v2.zip`: AOI 08, Delineation, monitoring 1, version 2
- `EMSR705_AOI08_DEL_PRODUCT_v3.zip`: AOI 08, Delineation, first product, version 3

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-analysis-extent/collection.json).
