# EMSR822 Wildfire in Bulgaria and Republic of Serbia: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR822](https://mapping.emergency.copernicus.eu/activations/EMSR822/), Wildfire in Bulgaria and Republic of Serbia (Wildfire, Bulgaria): 386 features from 10 product package(s), AOI 01 Rani lug, 02 Strumiany, 03 Lesovo. Rows by `source_layer`: notAnalysedA (356), imageFootprintA (20), areaOfInterestA (10). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR822. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR822] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr822-analysis-extent.parquet` (GeoParquet), `emsr822-analysis-extent.pmtiles` (tiles, layer `emsr822-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (356), `imageFootprintA` (20), `areaOfInterestA` (10) |
| `product_type` | `DEL` (375), `GRA` (6), `FEP` (5) |
| `obj_type` | `Not Analysed` (356), `Image Footprint` (20), `<null>` (10) |
| `or_src_name` | `SPOT-6-7` (243), `GeoSat-2` (92), `WorldView-2` (26), `<null>` (10) |

## Provenance

From the EMS Rapid Mapping API record of EMSR822 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR822_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR822_AOI02_DEL_MONIT01_v1.zip`: AOI 02, Delineation, monitoring 1, version 1
- `EMSR822_AOI02_DEL_MONIT02_v1.zip`: AOI 02, Delineation, monitoring 2, version 1
- `EMSR822_AOI02_DEL_MONIT03_v1.zip`: AOI 02, Delineation, monitoring 3, version 1
- `EMSR822_AOI02_DEL_MONIT04_v1.zip`: AOI 02, Delineation, monitoring 4, version 1
- `EMSR822_AOI02_DEL_PRODUCT_v1.zip`: AOI 02, Delineation, first product, version 1
- `EMSR822_AOI02_FEP_PRODUCT_v1.zip`: AOI 02, First Estimate, first product, version 1
- `EMSR822_AOI02_GRA_PRODUCT_v1.zip`: AOI 02, Grading, first product, version 1
- `EMSR822_AOI03_DEL_PRODUCT_v1.zip`: AOI 03, Delineation, first product, version 1
- `EMSR822_AOI03_FEP_PRODUCT_v1.zip`: AOI 03, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr822/emsr822-analysis-extent/collection.json).
