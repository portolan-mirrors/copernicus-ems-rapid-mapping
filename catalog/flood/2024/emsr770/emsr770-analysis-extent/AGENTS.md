# emsr770-analysis-extent: agent guide

EMSR770, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2024-10-04. AOIs: 01 Konjic, 02 Jablanica, 03 Bakovici.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR770_AOI01_DEL_MONIT01_v1.zip`, `EMSR770_AOI01_GRA_PRODUCT_v2.zip`, `EMSR770_AOI02_GRA_MONIT01_v1.zip`, `EMSR770_AOI02_GRA_MONIT02_v2.zip`, `EMSR770_AOI02_GRA_PRODUCT_v1.zip`, `EMSR770_AOI03_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 58; `areaOfInterestA` 6
- `product_type`: `GRA` 37; `DEL` 27
- `obj_type`: `Not Analysed` 38; `Image Footprint` 17; `<null>` 6; `Not Analysed - No data` 3
- `or_src_name`: `SPOT-6-7` 26; `Pleiades-1A-1B` 25; `<null>` 6; `WorldView-1` 4; `ESRI World Imagery` 2; `GeoEye-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr770/emsr770-analysis-extent/emsr770-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR770](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR770' selects this activation's. Not in it: `imageFootprintA`.
