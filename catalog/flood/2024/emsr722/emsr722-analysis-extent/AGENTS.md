# emsr722-analysis-extent: agent guide

EMSR722, Flood in Saarland region, Germany (Germany), activated 2024-05-17. AOIs: 01 Blies, 02 Saar.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR722_AOI01_DEL_MONIT01_v1.zip`, `EMSR722_AOI01_DEL_MONIT02_v1.zip`, `EMSR722_AOI01_DEL_MONIT03_v1.zip`, `EMSR722_AOI01_DEL_MONIT04_v1.zip`, `EMSR722_AOI01_DEL_PRODUCT_v1.zip`, `EMSR722_AOI02_DEL_MONIT01_v2.zip`, `EMSR722_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 20; `areaOfInterestA` 7
- `product_type`: `DEL` 27
- `obj_type`: `Image Footprint` 14; `<null>` 7; `Not Analysed - No data` 6
- `or_src_name`: `Sentinel-2` 7; `<null>` 7; `COSMO-SkyMed Second Generation` 4; `TerraSAR-X` 4; `RADARSAT-2` 3; `Sentinel-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr722/emsr722-analysis-extent/emsr722-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR722](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR722' selects this activation's. Not in it: `imageFootprintA`.
