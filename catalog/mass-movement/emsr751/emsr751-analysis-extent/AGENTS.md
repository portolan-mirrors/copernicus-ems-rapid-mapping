# emsr751-analysis-extent: agent guide

EMSR751, Mass movement in Campania Region, Italy (Italy), activated 2024-09-01. AOIs: 01 San Felice a Cancello.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR751_AOI01_GRA_PRODUCT_v1.zip`, `EMSR751_AOI01_REF_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `GRA` 4; `REF` 2
- `obj_type`: `Image Footprint` 3; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `<null>` 2; `Pleiades-1A-1B` 2; `WorldView-3` 1; `Pleiades Neo` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/mass-movement/emsr751/emsr751-analysis-extent/emsr751-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR751](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR751' selects this activation's. Not in it: `imageFootprintA`.
