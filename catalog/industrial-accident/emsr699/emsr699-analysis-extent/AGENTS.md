# emsr699-analysis-extent: agent guide

EMSR699, Industrial accident in Osijek, Croatia (Croatia), activated 2023-10-09. AOIs: 01 Brijest.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR699_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 2; `areaOfInterestA` 1
- `product_type`: `GRA` 3
- `obj_type`: `Image Footprint` 2; `<null>` 1
- `or_src_name`: `Pleiades Neo` 1; `<null>` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/industrial-accident/emsr699/emsr699-analysis-extent/emsr699-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR699](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR699' selects this activation's. Not in it: `imageFootprintA`.
