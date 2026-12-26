# EMSR915 Wildfire in Mallakaster municipality, Albania: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`imageFootprintA`, `notAnalysedA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR915](https://mapping.emergency.copernicus.eu/activations/EMSR915/), Wildfire in Mallakaster municipality, Albania (Wildfire, Albania): 27 features from 6 product package(s), AOI 01 Riban. Rows by `source_layer`: imageFootprintA (11), notAnalysedA (11), areaOfInterestA (5). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2026 European Union), EMSR915. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2026 European Union), [EMSR915] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr915-analysis-extent.parquet` (GeoParquet), `emsr915-analysis-extent.pmtiles` (tiles, layer `emsr915-analysis-extent`), `styles/default.json`.

## Columns

24 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `or_src_charter_id`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `imageFootprintA` (11), `notAnalysedA` (11), `areaOfInterestA` (5) |
| `product_type` | `DEL` (26), `FEP` (1) |
| `obj_type` | `Image Footprint` (11), `Not Analysed` (11), `<null>` (5) |
| `or_src_name` | `SPOT-6-7` (13), `Sentinel-2` (6), `<null>` (6), `GeoSat-2` (1) |

## Provenance

From the EMS Rapid Mapping API record of EMSR915 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR915_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR915_AOI01_DEL_MONIT02_v1.zip`: AOI 01, Delineation, monitoring 2, version 1
- `EMSR915_AOI01_DEL_MONIT03_v1.zip`: AOI 01, Delineation, monitoring 3, version 1
- `EMSR915_AOI01_DEL_MONIT04_v1.zip`: AOI 01, Delineation, monitoring 4, version 1
- `EMSR915_AOI01_DEL_PRODUCT_v1.zip`: AOI 01, Delineation, first product, version 1
- `EMSR915_AOI01_FEP_PRODUCT_v2.zip`: AOI 01, First Estimate, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr915/emsr915-analysis-extent/collection.json).
