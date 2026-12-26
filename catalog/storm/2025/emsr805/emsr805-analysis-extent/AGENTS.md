# emsr805-analysis-extent: agent guide

EMSR805, Tropical Cyclone ERICK-25 in Mexico (Mexico), activated 2025-06-19. AOIs: 01 Acapulco, 03 Corralero.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR805_AOI01_DEL_MONIT01_v1.zip`, `EMSR805_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `Sentinel-2` 1; `Sentinel-1` 1; `COSMO-SkyMed` 1; `ICEYE` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr805/emsr805-analysis-extent/emsr805-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR805](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR805' selects this activation's. Not in it: `imageFootprintA`.
