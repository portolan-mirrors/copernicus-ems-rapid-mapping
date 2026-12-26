# emsr803-analysis-extent: agent guide

EMSR803, Public event in Austria (Austria), activated 2025-06-06. AOIs: 01 Pannonia Fields II.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR803_AOI01_DEL_MONIT01_v1.zip`, `EMSR803_AOI01_DEL_MONIT02_v1.zip`, `EMSR803_AOI01_DEL_MONIT03_v1.zip`, `EMSR803_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `DEL` 12
- `obj_type`: `Image Footprint` 8; `<null>` 4
- `or_src_name`: `Pleiades Neo` 5; `<null>` 4; `Pleiades-1A-1B` 2; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr803/emsr803-analysis-extent/emsr803-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR803](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR803' selects this activation's. Not in it: `imageFootprintA`.
