# emsr766-analysis-extent: agent guide

EMSR766, Flood in Croatia (Croatia), activated 2024-09-24. AOIs: 01 Osijek, 02 Vukovar.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR766_AOI01_DEL_MONIT01_v1.zip`, `EMSR766_AOI01_DEL_MONIT02_v1.zip`, `EMSR766_AOI01_DEL_PRODUCT_v1.zip`, `EMSR766_AOI02_DEL_MONIT01_v1.zip`, `EMSR766_AOI02_DEL_MONIT02_v1.zip`, `EMSR766_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 17; `areaOfInterestA` 6
- `product_type`: `DEL` 23
- `obj_type`: `Image Footprint` 13; `<null>` 6; `Not Analysed - No data` 4
- `or_src_name`: `COSMO-SkyMed` 8; `<null>` 6; `Sentinel-2` 6; `PAZ-1` 2; `Not Applicable` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr766/emsr766-analysis-extent/emsr766-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR766](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR766' selects this activation's. Not in it: `imageFootprintA`.
