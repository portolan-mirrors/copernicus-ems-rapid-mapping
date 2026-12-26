# emsr741-analysis-extent: agent guide

EMSR741, Oil Spill in Manila Bay, Philippines (Philippines), activated 2024-07-25. AOIs: 01 Manila Bay.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR741_AOI01_DEL_MONIT01_v4.zip`, `EMSR741_AOI01_DEL_MONIT02_v3.zip`, `EMSR741_AOI01_DEL_MONIT05_v1.zip`, `EMSR741_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 12; `areaOfInterestA` 4
- `product_type`: `DEL` 16
- `obj_type`: `Image Footprint` 8; `<null>` 4; `Not Analysed - No data` 3; `Not Analysed` 1
- `or_src_name`: `Sentinel-2` 4; `<null>` 4; `RADARSAT-2` 3; `TerraSAR-X` 2; `PAZ-1` 2; `Sentinel-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr741/emsr741-analysis-extent/emsr741-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR741](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR741' selects this activation's. Not in it: `imageFootprintA`.
