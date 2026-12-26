# emsr742-analysis-extent: agent guide

EMSR742, Storm in Latvia (Latvia), activated 2024-07-29. AOIs: 01 Jelgava, 03 Bauska.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR742_AOI01_DEL_MONIT01_v1.zip`, `EMSR742_AOI01_DEL_MONIT02_v2.zip`, `EMSR742_AOI01_GRA_PRODUCT_v1.zip`, `EMSR742_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 335; `areaOfInterestA` 4
- `product_type`: `GRA` 323; `DEL` 16
- `obj_type`: `Not Analysed` 316; `Image Footprint` 13; `Not Analysed - No data` 6; `<null>` 4
- `or_src_name`: `GeoEye-1` 318; `COSMO-SkyMed` 6; `<null>` 4; `Pleiades Neo` 4; `Sentinel-2` 3; `ICEYE` 2; `COSMO-SkyMed Second Generation` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr742/emsr742-analysis-extent/emsr742-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR742](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR742' selects this activation's. Not in it: `imageFootprintA`.
