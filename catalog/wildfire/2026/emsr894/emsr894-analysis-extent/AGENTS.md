# emsr894-analysis-extent: agent guide

EMSR894, Wildfire in Fontainebleau, France (France), activated 2026-07-13. AOIs: 01 Fontainebleau.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR894_AOI01_DEL_MONIT01_v1.zip`, `EMSR894_AOI01_DEL_PRODUCT_v2.zip`, `EMSR894_AOI01_FEP_PRODUCT_v1.zip`, `EMSR894_AOI01_GRA_MONIT01_v1.zip`, `EMSR894_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 761; `imageFootprintA` 9; `areaOfInterestA` 5
- `product_type`: `DEL` 737; `FEP` 19; `GRA` 19
- `obj_type`: `Not Analysed` 761; `Image Footprint` 9; `<null>` 5
- `or_src_name`: `Not Applicable` 731; `Sentinel-2` 18; `Legion` 16; `<null>` 5; `ESRI World Imagery` 4; `GeoSat-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-analysis-extent/emsr894-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR894](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR894' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
