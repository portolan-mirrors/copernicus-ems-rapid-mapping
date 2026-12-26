# emsr764-analysis-extent: agent guide

EMSR764, Flood in Lower Austria, Austria (Austria), activated 2024-09-22. AOIs: 01 Mank, 02 Lilienfeld, 03 Gaming, 04 Frankenfels.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR764_AOI01_GRA_PRODUCT_v1.zip`, `EMSR764_AOI02_GRA_PRODUCT_v2.zip`, `EMSR764_AOI03_GRA_PRODUCT_v2.zip`, `EMSR764_AOI04_GRA_MONIT01_v1.zip`, `EMSR764_AOI04_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 15; `areaOfInterestA` 5
- `product_type`: `GRA` 20
- `obj_type`: `Image Footprint` 10; `Not Analysed` 5; `<null>` 5
- `or_src_name`: `WorldView-3` 10; `<null>` 5; `PlanetScope` 4; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr764/emsr764-analysis-extent/emsr764-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR764](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR764' selects this activation's. Not in it: `imageFootprintA`.
