# emsr834-analysis-extent: agent guide

EMSR834, Wildfire in Chios, Greece (Greece), activated 2025-08-12. AOIs: 01 Volissos.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR834_AOI01_DEL_MONIT01_v1.zip`, `EMSR834_AOI01_DEL_MONIT02_v2.zip`, `EMSR834_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `notAnalysedA` 3; `areaOfInterestA` 3
- `product_type`: `DEL` 13
- `obj_type`: `Image Footprint` 6; `Not Analysed` 3; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `GeoEye-1` 3; `Legion` 3; `<null>` 3; `Sentinel-2` 3; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr834/emsr834-analysis-extent/emsr834-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR834](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR834' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
