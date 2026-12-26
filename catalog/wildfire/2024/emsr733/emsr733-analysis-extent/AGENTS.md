# emsr733-analysis-extent: agent guide

EMSR733, Wildfire in Attica, Greece (Greece), activated 2024-07-01. AOIs: 01 Katsimidhi, 02 Stamata, 03 Keratea.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR733_AOI01_GRA_PRODUCT_v1.zip`, `EMSR733_AOI02_GRA_PRODUCT_v1.zip`, `EMSR733_AOI03_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `GRA` 9
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `WorldView-3` 3; `<null>` 3; `SPOT-6-7` 1; `ESRI World Imagery` 1; `PlanetScope` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr733/emsr733-analysis-extent/emsr733-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR733](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR733' selects this activation's. Not in it: `imageFootprintA`.
