# emsr718-analysis-extent: agent guide

EMSR718, Flood in Ireland (Ireland), activated 2024-04-12. AOIs: 02 Lough Funshinagh.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR718_AOI02_DEL_MONIT01_v2.zip`, `EMSR718_AOI02_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 2
- `product_type`: `DEL` 8
- `obj_type`: `Image Footprint` 5; `<null>` 2; `Not Analysed` 1
- `or_src_name`: `COSMO-SkyMed` 2; `Sentinel-2` 2; `<null>` 2; `PAZ-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr718/emsr718-analysis-extent/emsr718-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR718](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR718' selects this activation's. Not in it: `imageFootprintA`.
