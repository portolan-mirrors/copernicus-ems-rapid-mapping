# emsr757-analysis-extent: agent guide

EMSR757, Flood in March, Morava Basins, Slovakia (Slovakia), activated 2024-09-13. AOIs: 01 Morava, 02 Myjava.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR757_AOI01_DEL_MONIT01_v1.zip`, `EMSR757_AOI01_DEL_MONIT02_v1.zip`, `EMSR757_AOI01_DEL_MONIT03_v1.zip`, `EMSR757_AOI01_DEL_PRODUCT_v1.zip`, `EMSR757_AOI02_DEL_MONIT01_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 14; `areaOfInterestA` 5
- `product_type`: `DEL` 19
- `obj_type`: `Image Footprint` 10; `<null>` 5; `Not Analysed - No data` 4
- `or_src_name`: `Sentinel-2` 6; `COSMO-SkyMed Second Generation` 5; `<null>` 5; `RADARSAT-2` 2; `Sentinel-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr757/emsr757-analysis-extent/emsr757-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR757](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR757' selects this activation's. Not in it: `imageFootprintA`.
