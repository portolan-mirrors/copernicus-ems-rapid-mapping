# EMSR706 Flood in northern France: observed event (hazard extent)

The observed event (hazard extent) layers (`waterDepthA`, `waterExtentA`, `observedEventA`, `maximumWaterExtentA`) of the Copernicus EMS Rapid Mapping activation [EMSR706](https://mapping.emergency.copernicus.eu/activations/EMSR706/), Flood in northern France (Flood, France): 27,473 features from 16 product package(s), AOI 01 Calais, 02 Desvres, 03 Lumbres, 04 Nordausques, 05 Wormhout, 07 Montreuil-sur-Mer. Rows by `notation`: null on 13,299; Not Applicable (8,131), Flooded area (6,003), 997 (40). Read [AGENTS.md](AGENTS.md) for the values and a query.

## License

Full, free and open under the Copernicus data policy, with the credit line below. The terms are quoted in the [catalog README](../../../../README.md#license), from the EMS [citation guidelines](https://mapping.emergency.copernicus.eu/about/citation-guidelines/).

## Credit

Use: Copernicus Emergency Management Service (© 2023 European Union), EMSR706. For one map or dataset EMS asks for the form "Copernicus Emergency Management Service (© 2023 European Union), [EMSR706] <AOI name> (AOI<nn>): <Product type>".

Files: `emsr706-observed-event.parquet` (GeoParquet), `emsr706-observed-event.pmtiles` (tiles, layer `emsr706-observed-event`), `styles/default.json`.

## Columns

23 columns: `activation`, `aoi_number`, `aoi_name`, `product_type`, `product`, `monitoring_number`, `product_version`, `source_layer`, `source_file`, `event_type`, `obj_desc`, `det_method`, `notation`, `dmg_src_id`, `area`, `dmg_src_name`, `dmg_src_date`, `dmg_src_time`, `dmg_src_resolution`, `dmg_src_phase`, `value`, `geometry`, `bbox`. Their meanings: the catalog's [column reference](../../../../columns.md); types and meanings for machines: `table:columns`.

| Column | Most rows here |
|---|---|
| `source_layer` | `waterDepthA` (13,299), `waterExtentA` (5,652), `observedEventA` (4,611), `maximumWaterExtentA` (3,911) |
| `product_type` | `DEL` (27,239), `FEP` (234) |
| `event_type` | `<null>` (22,862), `5-Flood` (4,611) |
| `obj_desc` | `Water Depth` (13,299), `Water Extent` (5,652), `Riverine flood` (4,611), `Maximum Water Extent` (3,911) |
| `notation` | `<null>` (13,299), `Not Applicable` (8,131), `Flooded area` (6,003), `997` (40) |
| `det_method` | `Semi-automatic extraction` (27,239), `Photo-interpretation` (234) |
| `dmg_src_name` | `Not Applicable` (22,862), `COSMO-SkyMed` (2,721), `Sentinel-1` (744), `SPOT-6-7` (605) |
| `value` | `<null>` (14,174), `0.15 - 0.50` (7,065), `0.50 - 1.00` (4,456), `1.00 - 2.00` (1,503) |

## Provenance

From the EMS Rapid Mapping API record of EMSR706 and its product packages; the method (one request a second, values unchanged except text `area` and `elev` read as numbers, Hilbert-ordered GeoParquet, a row-count guard) is in the [catalog README](../../../../README.md#provenance) and in `processing_notes`.

- `EMSR706_AOI01_DEL_PRODUCT_v4.zip`: AOI 01, Delineation, first product, version 4
- `EMSR706_AOI01_FEP_PRODUCT_v1.zip`: AOI 01, First Estimate, first product, version 1
- `EMSR706_AOI02_DEL_MONIT01_v2.zip`: AOI 02, Delineation, monitoring 1, version 2
- `EMSR706_AOI02_DEL_PRODUCT_v2.zip`: AOI 02, Delineation, first product, version 2
- `EMSR706_AOI03_DEL_MONIT01_v3.zip`: AOI 03, Delineation, monitoring 1, version 3
- `EMSR706_AOI03_DEL_PRODUCT_v2.zip`: AOI 03, Delineation, first product, version 2
- `EMSR706_AOI04_DEL_MONIT01_v2.zip`: AOI 04, Delineation, monitoring 1, version 2
- `EMSR706_AOI04_DEL_MONIT02_v2.zip`: AOI 04, Delineation, monitoring 2, version 2
- `EMSR706_AOI04_DEL_PRODUCT_v2.zip`: AOI 04, Delineation, first product, version 2
- `EMSR706_AOI05_DEL_MONIT01_v2.zip`: AOI 05, Delineation, monitoring 1, version 2
- `EMSR706_AOI05_DEL_PRODUCT_v2.zip`: AOI 05, Delineation, first product, version 2
- `EMSR706_AOI07_DEL_MONIT01_v2.zip`: AOI 07, Delineation, monitoring 1, version 2
- `EMSR706_AOI07_DEL_MONIT02_v2.zip`: AOI 07, Delineation, monitoring 2, version 2
- `EMSR706_AOI07_DEL_MONIT03_v2.zip`: AOI 07, Delineation, monitoring 3, version 2
- `EMSR706_AOI07_DEL_MONIT04_v2.zip`: AOI 07, Delineation, monitoring 4, version 2
- `EMSR706_AOI07_DEL_PRODUCT_v2.zip`: AOI 07, Delineation, first product, version 2

Open it in the [data browser](https://browser.portolan-sdi.org/#/external/data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr706/emsr706-observed-event/collection.json).
