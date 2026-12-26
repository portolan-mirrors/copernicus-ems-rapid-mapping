# emsr668-analysis-extent: agent guide

EMSR668, Flood in Norway (Norway), activated 2023-05-22. AOIs: 01 Drammen, 02 Amot, 03 Honefoss, 04 Jordet, 05 Alta.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR668_AOI01_DEL_MONIT01_v1.zip`, `EMSR668_AOI01_DEL_PRODUCT_v2.zip`, `EMSR668_AOI02_DEL_MONIT01_v1.zip`, `EMSR668_AOI02_DEL_PRODUCT_v2.zip`, `EMSR668_AOI03_DEL_PRODUCT_v1.zip`, `EMSR668_AOI04_DEL_PRODUCT_v1.zip`, `EMSR668_AOI05_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 16; `areaOfInterestA` 7
- `product_type`: `DEL` 23
- `obj_type`: `Image Footprint` 16; `<null>` 7
- `or_src_name`: `<null>` 7; `SPOT-6-7` 6; `COSMO-SkyMed` 5; `RADARSAT-2` 2; `Sentinel-1` 2; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr668/emsr668-analysis-extent/emsr668-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR668](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR668' selects this activation's. Not in it: `imageFootprintA`.
