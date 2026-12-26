# EMSR831 Wildfire in Beiras e Serra da Estrela, Portugal: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR831](https://mapping.emergency.copernicus.eu/activations/EMSR831/), Wildfire in Beiras e Serra da Estrela, Portugal (Wildfire, Portugal): 3,029 features from 20 product package(s), AOI 01 Trancoso, 02 Barroca Grande. Rows by `source_layer`: notAnalysedA (2,970), imageFootprintA (39), areaOfInterestA (20). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR831. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR831] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr831-analysis-extent.parquet` (GeoParquet), `emsr831-analysis-extent.pmtiles` (tiles, layer `emsr831-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (2,970), `imageFootprintA` (39), `areaOfInterestA` (20) |
| `product_type` | `DEL` (2,069), `FEP` (960) |
| `obj_type` | `Not Analysed` (2,970), `Image Footprint` (38), `<null>` (20), `Not Analysed - No data` (1) |
| `or_src_name` | `SPOT-6-7` (1,294), `Sentinel-2` (1,052), `GeoEye-1` (622), `PlanetScope` (21) |

## Provenance

From the EMS Rapid Mapping API record of EMSR831 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR831_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR831_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR831_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR831_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR831_AOI01_DEL_MONIT05_v1.zip`: AOI 01, Delineation, monitoring 5, version 1
- `EMSR831_AOI01_DEL_MONIT06_v1.zip`: AOI 01, Delineation, monitoring 6, version 1
- `EMSR831_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR831_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR831_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR831_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR831_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR831_AOI02_DEL_MONIT04_v2.zip`: AOI 02, Delineation, monitoring 4, version 2
- `EMSR831_AOI02_DEL_MONIT05_v1.zip`: AOI 02, Delineation, monitoring 5, version 1
- `EMSR831_AOI02_DEL_MONIT06_v1.zip`: AOI 02, Delineation, monitoring 6, version 1
- `EMSR831_AOI02_DEL_MONIT07_v1.zip`: AOI 02, Delineation, monitoring 7, version 1
- `EMSR831_AOI02_DEL_MONIT08_v2.zip`: AOI 02, Delineation, monitoring 8, version 2
- `EMSR831_AOI02_DEL_MONIT09_v1.zip`: AOI 02, Delineation, monitoring 9, version 1
- `EMSR831_AOI02_DEL_MONIT10_v1.zip`: AOI 02, Delineation, monitoring 10, version 1
- `EMSR831_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR831_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr831/emsr831-analysis-extent/collection.json).
