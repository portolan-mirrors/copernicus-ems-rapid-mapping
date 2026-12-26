# emsr708-analysis-extent: agent guide

EMSR708, Flood in Belgium (Belgium), activated 2023-11-10. AOIs: 01 Westhoek, 02 Kachtem, 03 Moorsele Wevelgem.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR708_AOI01_DEL_MONIT01_v3.zip`, `EMSR708_AOI01_DEL_MONIT02_v2.zip`, `EMSR708_AOI01_DEL_MONIT03_v2.zip`, `EMSR708_AOI01_DEL_PRODUCT_v3.zip`, `EMSR708_AOI02_DEL_MONIT01_v3.zip`, `EMSR708_AOI03_DEL_MONIT01_v3.zip`, `EMSR708_AOI03_DEL_MONIT02_v3.zip`, `EMSR708_AOI03_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 18; `areaOfInterestA` 8
- `product_type`: `DEL` 26
- `obj_type`: `Image Footprint` 16; `<null>` 8; `Not Analysed - No data` 2
- `or_src_name`: `<null>` 8; `Sentinel-1` 5; `Sentinel-2` 4; `ESRI World Imagery` 4; `COSMO-SkyMed` 3; `PAZ-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr708/emsr708-analysis-extent/emsr708-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR708](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR708' selects this activation's. Not in it: `imageFootprintA`.
