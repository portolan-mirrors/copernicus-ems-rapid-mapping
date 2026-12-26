# emsr737-analysis-extent: agent guide

EMSR737, Wildfire in Korinthia, Greece (Greece), activated 2024-07-13. AOIs: 01 Stimagka.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR737_AOI01_DEL_MONIT01_v3.zip`, `EMSR737_AOI01_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17; `areaOfInterestA` 2
- `product_type`: `DEL` 19
- `obj_type`: `Not Analysed` 13; `Image Footprint` 4; `<null>` 2
- `or_src_name`: `Sentinel-2` 16; `<null>` 2; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr737/emsr737-analysis-extent/emsr737-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR737](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR737' selects this activation's. Not in it: `imageFootprintA`.
