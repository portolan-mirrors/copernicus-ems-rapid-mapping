# EMSR835 Wildfire in Ipeiros, Greece: analysis extent (AOI, image footprints, not analysed)

The analysis extent (AOI, image footprints, not analysed) layers (`notAnalysedA`, `imageFootprintA`, `areaOfInterestA`) of the Copernicus EMS Rapid Mapping activation [EMSR835](https://mapping.emergency.copernicus.eu/activations/EMSR835/), Wildfire in Ipeiros, Greece (Wildfire, Greece): 103 features from 4 product package(s), AOI 01 Gymnotopos. Rows by `source_layer`: notAnalysedA (89), imageFootprintA (10), areaOfInterestA (4). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2025 European Union), EMSR835. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2025 European Union), [EMSR835] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr835-analysis-extent.parquet` (GeoParquet), `emsr835-analysis-extent.pmtiles` (tiles, layer `emsr835-analysis-extent`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `emsr_id`, `glide_no`, `area_id`, `locality`, `map_type`, `obj_type`, `or_src_id`, `or_src_name`, `or_src_date`, `or_src_time`, `or_src_resolution`, `or_src_phase`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `notAnalysedA` (89), `imageFootprintA` (10), `areaOfInterestA` (4) |
| `product_type` | `DEL` (100), `FEP` (3) |
| `obj_type` | `Not Analysed` (89), `Image Footprint` (7), `<null>` (4), `Not Analysed - No data` (3) |
| `or_src_name` | `GeoEye-1` (71), `SPOT-6-7` (20), `<null>` (4), `Sentinel-2` (3) |

## Provenance

From the EMS Rapid Mapping API record of EMSR835 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR835_AOI01_DEL_MONIT01_v1.zip`: AOI 01, Delineation, monitoring 1, version 1
- `EMSR835_AOI01_DEL_MONIT02_v2.zip`: AOI 01, Delineation, monitoring 2, version 2
- `EMSR835_AOI01_DEL_PRODUCT_v2.zip`: AOI 01, Delineation, first product, version 2
- `EMSR835_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr835/emsr835-analysis-extent/collection.json).
