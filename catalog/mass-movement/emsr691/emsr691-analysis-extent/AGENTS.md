# emsr691-analysis-extent: agent guide

EMSR691, Landslide in western Slovenia (Slovenia), activated 2023-08-31. AOIs: 01 Pasja Ravan.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR691_AOI01_GRA_MONIT01_v1.zip`, `EMSR691_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 22; `areaOfInterestA` 2
- `product_type`: `GRA` 24
- `obj_type`: `Not Analysed` 18; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Pleiades-1A-1B` 19; `WorldView-3` 2; `<null>` 2; `Drone Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr691/emsr691-analysis-extent/emsr691-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR691](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR691' selects this activation's. Not in it: `imageFootprintA`.
