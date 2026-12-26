# emsr866-analysis-extent: agent guide

EMSR866, Flood in New Aquitaine, France (France), activated 2026-02-11. AOIs: 01 Cognac, 02 Libourne, 03 Bergerac, 04 Perigueux, 05 Angouleme, 06 Bordeaux, 07 Fumel.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR866_AOI01_DEL_MONIT01_v1.zip`, `EMSR866_AOI01_DEL_PRODUCT_v2.zip`, `EMSR866_AOI02_DEL_MONIT01_v2.zip`, `EMSR866_AOI02_DEL_PRODUCT_v2.zip`, `EMSR866_AOI03_DEL_MONIT01_v1.zip`, `EMSR866_AOI03_DEL_PRODUCT_v2.zip`, `EMSR866_AOI04_DEL_MONIT01_v1.zip`, `EMSR866_AOI04_DEL_PRODUCT_v2.zip`, `EMSR866_AOI05_DEL_MONIT01_v2.zip`, `EMSR866_AOI05_DEL_PRODUCT_v3.zip`, `EMSR866_AOI06_DEL_MONIT01_v3.zip`, `EMSR866_AOI06_DEL_PRODUCT_v1.zip`, `EMSR866_AOI07_DEL_MONIT01_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 33; `areaOfInterestA` 13
- `product_type`: `DEL` 46
- `obj_type`: `Image Footprint` 28; `<null>` 13; `Not Analysed - No data` 5
- `or_src_name`: `Sentinel-2` 15; `Sentinel-1` 14; `<null>` 13; `TerraSAR-X` 2; `RADARSAT-2` 1; `COSMO-SkyMed Second Generation` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr866/emsr866-analysis-extent/emsr866-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR866](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR866' selects this activation's. Not in it: `imageFootprintA`.
