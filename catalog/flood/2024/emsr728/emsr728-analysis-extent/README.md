# EMSR728 Flood in Germany: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR728](https://mapping.emergency.copernicus.eu/activations/EMSR728/), Flood in Germany (Flood, Germany): 593 features from 24 product package(s), AOI 01 Stuttgart, 03 Regensburg, 04 Donauwoerth, 05 Landshut, 06 Landsberg am Lech, 07 Weiden in der Oberpfalz, 08 Cham, 09 Bogen. Rows by `source_layer`: imageFootprintA (569), areaOfInterestA (24). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2024 European Union), EMSR728. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2024 European Union), [EMSR728] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr728-analysis-extent.parquet` (GeoParquet), `emsr728-analysis-extent.pmtiles` (tiles, layer `emsr728-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (569), `areaOfInterestA` (24) |
| `product_type` | `DEL` (513), `GRA` (80) |
| `obj_type` | `Not Analysed` (477), `Image Footprint` (58), `Not Analysed - No data` (34), `<null>` (24) |
| `or_src_name` | `Sentinel-2` (428), `Pleiades-1A-1B` (76), `<null>` (24), `COSMO-SkyMed` (13) |

## Provenance

From the EMS Rapid Mapping API record of EMSR728 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR728_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR728_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR728_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR728_AOI03_DEL_MONIT01_v2.zip`: AOI 03, Delineation, monitoring 1, version 2
- `EMSR728_AOI03_DEL_MONIT02_v2.zip`: AOI 03, Delineation, monitoring 2, version 2
- `EMSR728_AOI03_DEL_MONIT03_v2.zip`: AOI 03, Delineation, monitoring 3, version 2
- `EMSR728_AOI03_DEL_MONIT04_v3.zip`: AOI 03, Delineation, monitoring 4, version 3
- `EMSR728_AOI03_DEL_MONIT05_v1.zip`: AOI 03, Delineation, monitoring 5, version 1
- `EMSR728_AOI03_DEL_MONIT06_v1.zip`: AOI 03, Delineation, monitoring 6, version 1
- `EMSR728_AOI04_DEL_MONIT01_v1.zip`: AOI 04, Delineation, monitoring 1, version 1
- `EMSR728_AOI04_DEL_MONIT02_v1.zip`: AOI 04, Delineation, monitoring 2, version 1
- `EMSR728_AOI04_DEL_MONIT03_v1.zip`: AOI 04, Delineation, monitoring 3, version 1
- `EMSR728_AOI04_DEL_MONIT04_v1.zip`: AOI 04, Delineation, monitoring 4, version 1
- `EMSR728_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR728_AOI05_DEL_MONIT01_v1.zip`: AOI 05, Delineation, monitoring 1, version 1
- `EMSR728_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR728_AOI06_DEL_MONIT01_v1.zip`: AOI 06, Delineation, monitoring 1, version 1
- `EMSR728_AOI06_DEL_PRODUCT_v2.zip`: AOI 06, Delineation, first product, version 2
- `EMSR728_AOI07_DEL_MONIT01_v1.zip`: AOI 07, Delineation, monitoring 1, version 1
- `EMSR728_AOI07_DEL_MONIT02_v2.zip`: AOI 07, Delineation, monitoring 2, version 2
- `EMSR728_AOI07_DEL_MONIT03_v2.zip`: AOI 07, Delineation, monitoring 3, version 2
- `EMSR728_AOI08_DEL_MONIT01_v1.zip`: AOI 08, Delineation, monitoring 1, version 1
- `EMSR728_AOI08_DEL_PRODUCT_v2.zip`: AOI 08, Delineation, first product, version 2
- `EMSR728_AOI09_GRA_PRODUCT_v1.zip`: AOI 09, Grading, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr728/emsr728-analysis-extent/collection.json).
