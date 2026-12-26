# EMSR705 Flood in Tuscany region, Italy: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA`, `observedEventP`) of the Copernicus EMS Rapid Mapping activation [EMSR705](https://mapping.emergency.copernicus.eu/activations/EMSR705/), Flood in Tuscany region, Italy (Flood, Italy): 7,060 features from 10 product package(s), AOI 01 Prato, 02 Fucecchio, 03 Pontedera, 04 Quarrata, 06 Montemurlo, 08 Orentano. Rows by `notation`: null on 3,471; Not Applicable (2,213), Flooded area (1,223), Flood trace (147), and 1 more values (6 rows). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR705. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR705] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr705-observed-event.parquet` (GeoParquet), `emsr705-observed-event.pmtiles` (tiles, layer `emsr705-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (3,471), `waterExtentA` (1,521), `observedEventA` (1,455), `maximumWaterExtentA` (607) |
| `product_type` | `DEL` (6,762), `GRA` (298) |
| `event_type` | `<null>` (5,599), `5-Flood` (1,461) |
| `obj_desc` | `Water Depth` (3,471), `Water Extent` (1,521), `Riverine flood` (1,261), `Maximum Water Extent` (607) |
| `notation` | `<null>` (3,471), `Not Applicable` (2,213), `Flooded area` (1,223), `Flood trace` (147) |
| `det_method` | `Semi-automatic extraction` (6,762), `Photo-interpretation` (298) |
| `dmg_src_name` | `Not Applicable` (5,599), `COSMO-SkyMed` (999), `Pleiades-1A-1B` (298), `Sentinel-1` (164) |
| `value` | `<null>` (3,589), `0.15 - 0.50` (2,097), `0.50 - 1.00` (745), `1.00 - 2.00` (432) |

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

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-observed-event/collection.json).
