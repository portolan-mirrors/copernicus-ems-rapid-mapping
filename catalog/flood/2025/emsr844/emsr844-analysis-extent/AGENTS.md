# emsr844-analysis-extent: agent guide

EMSR844, Flood in Viet Nam (Viet Nam), activated 2025-10-11. AOIs: 01 Quang Chau.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR844_AOI01_DEL_MONIT01_v1.zip`, `EMSR844_AOI01_DEL_MONIT02_v2.zip`, `EMSR844_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 185; `imageFootprintA` 7; `areaOfInterestA` 3
- `product_type`: `DEL` 195
- `obj_type`: `Not Analysed` 185; `Image Footprint` 6; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `Sentinel-2` 189; `<null>` 3; `ICEYE` 1; `COSMO-SkyMed` 1; `Not Applicable` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr844/emsr844-analysis-extent/emsr844-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR844](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR844' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
