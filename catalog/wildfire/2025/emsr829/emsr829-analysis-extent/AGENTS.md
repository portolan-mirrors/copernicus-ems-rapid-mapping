# emsr829-analysis-extent: agent guide

EMSR829, Wildfire in Western Greece, Greece (Greece), activated 2025-08-09. AOIs: 01 Hrakleia.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR829_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `DEL` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `<null>` 1; `PlanetScope` 1; `Sentinel-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr829/emsr829-analysis-extent/emsr829-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR829](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR829' selects this activation's. Not in it: `imageFootprintA`.
