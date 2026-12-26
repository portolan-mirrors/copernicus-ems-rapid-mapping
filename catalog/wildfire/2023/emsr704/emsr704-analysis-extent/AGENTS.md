# emsr704-analysis-extent: agent guide

EMSR704, Wildfire in Valencia region, Spain (Spain), activated 2023-11-02. AOIs: 01 Villalonga.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR704_AOI01_DEL_PRODUCT_v2.zip`, `EMSR704_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 65; `areaOfInterestA` 2
- `product_type`: `DEL` 38; `GRA` 29
- `obj_type`: `Not Analysed` 59; `Image Footprint` 6; `<null>` 2
- `or_src_name`: `SPOT-6-7` 36; `SkySat` 25; `<null>` 2; `PlanetScope` 2; `Sentinel-2` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr704/emsr704-analysis-extent/emsr704-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR704](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR704' selects this activation's. Not in it: `imageFootprintA`.
