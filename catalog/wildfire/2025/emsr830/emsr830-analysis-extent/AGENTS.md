# emsr830-analysis-extent: agent guide

EMSR830, Wildfire in Campania, Italy (Italy), activated 2025-08-09. AOIs: 01 Terzigno.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR830_AOI01_DEL_MONIT01_v1.zip`, `EMSR830_AOI01_DEL_MONIT02_v1.zip`, `EMSR830_AOI01_DEL_PRODUCT_v2.zip`, `EMSR830_AOI01_FEP_PRODUCT_v1.zip`, `EMSR830_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 9; `areaOfInterestA` 5; `notAnalysedA` 4
- `product_type`: `DEL` 9; `FEP` 6; `GRA` 3
- `obj_type`: `Image Footprint` 9; `<null>` 5; `Not Analysed` 4
- `or_src_name`: `Sentinel-2` 5; `<null>` 5; `ESRI World Imagery` 4; `SPOT-6-7` 1; `WorldView-2` 1; `WorldView-3` 1; `Legion` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr830/emsr830-analysis-extent/emsr830-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR830](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR830' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
