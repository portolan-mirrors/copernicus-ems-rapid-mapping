# EMSR904 Wildfire in Aviemore, United Kingdom: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR904](https://mapping.emergency.copernicus.eu/activations/EMSR904/), Wildfire in Aviemore, United Kingdom (Wildfire, United Kingdom): 823 features from 3 product package(s), AOI 01 Aviemore. Rows by `source_layer`: notAnalysedA (814), imageFootprintA (6), areaOfInterestA (3). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR904. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR904] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr904-analysis-extent.parquet` (GeoParquet), `emsr904-analysis-extent.pmtiles` (tiles, layer `emsr904-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (814), `imageFootprintA` (6), `areaOfInterestA` (3) |
| `product_type` | `FEP` (434), `DEL` (389) |
| `obj_type` | `Not Analysed` (814), `Image Footprint` (6), `<null>` (3) |
| `or_src_name` | `Sentinel-2` (820), `<null>` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR904 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR904_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR904_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR904_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr904/emsr904-analysis-extent/collection.json).
