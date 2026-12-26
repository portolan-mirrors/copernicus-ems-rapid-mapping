# emsr937-analysis-extent: agent guide

EMSR937, Mass Movement in Manteigas, Portugal (Portugal), activated 2026-11-20. AOIs: 01 Manteigas.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR937_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `<null>` 1; `Pleiades Neo` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr937/emsr937-analysis-extent/emsr937-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR937](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR937' selects this activation's. Not in it: `imageFootprintA`.
