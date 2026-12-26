# emsr706-analysis-extent: agent guide

EMSR706, Flood in northern France (France), activated 2023-11-07. AOIs: 01 Calais, 02 Desvres, 03 Lumbres, 04 Nordausques, 05 Wormhout, 07 Montreuil-sur-Mer.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR706_AOI01_DEL_PRODUCT_v4.zip`, `EMSR706_AOI01_FEP_PRODUCT_v1.zip`, `EMSR706_AOI02_DEL_MONIT01_v2.zip`, `EMSR706_AOI02_DEL_PRODUCT_v2.zip`, `EMSR706_AOI03_DEL_MONIT01_v3.zip`, `EMSR706_AOI03_DEL_PRODUCT_v2.zip`, `EMSR706_AOI04_DEL_MONIT01_v2.zip`, `EMSR706_AOI04_DEL_MONIT02_v2.zip`, `EMSR706_AOI04_DEL_PRODUCT_v2.zip`, `EMSR706_AOI05_DEL_MONIT01_v2.zip`, `EMSR706_AOI05_DEL_PRODUCT_v2.zip`, `EMSR706_AOI07_DEL_MONIT01_v2.zip`, `EMSR706_AOI07_DEL_MONIT02_v2.zip`, `EMSR706_AOI07_DEL_MONIT03_v2.zip`, `EMSR706_AOI07_DEL_MONIT04_v2.zip`, `EMSR706_AOI07_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 136; `areaOfInterestA` 16
- `product_type`: `DEL` 149; `FEP` 3
- `obj_type`: `Not Analysed` 96; `Image Footprint` 36; `<null>` 16; `Not Analysed - No data` 4
- `or_src_name`: `SPOT-6-7` 97; `Sentinel-2` 20; `<null>` 16; `COSMO-SkyMed` 7; `Sentinel-1` 7; `PAZ-1` 3; `TERRASAR-X` 1; `RADARSAT-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr706/emsr706-analysis-extent/emsr706-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR706](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR706' selects this activation's. Not in it: `imageFootprintA`.
