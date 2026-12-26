# emsr790-analysis-extent: agent guide

EMSR790, Storm in La Reunion, France (France), activated 2025-02-27. AOIs: 02 Saint Denis, 03 Saint Benoit.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR790_AOI02_GRA_PRODUCT_v1.zip`, `EMSR790_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 108; `areaOfInterestA` 2
- `product_type`: `GRA` 110
- `obj_type`: `Not Analysed` 103; `Image Footprint` 5; `<null>` 2
- `or_src_name`: `WorldView-3` 105; `<null>` 2; `WorldView-2` 1; `ESRI World Imagery` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr790/emsr790-analysis-extent/emsr790-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR790](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR790' selects this activation's. Not in it: `imageFootprintA`.
