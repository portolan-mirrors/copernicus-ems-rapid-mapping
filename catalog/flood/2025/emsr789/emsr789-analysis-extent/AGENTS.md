# emsr789-analysis-extent: agent guide

EMSR789, Flood in Ecuador (Ecuador), activated 2025-02-26. AOIs: 01 Tosagua, 02 Portoviejo, 05 Poza Honda dam, 06 Pinas, 11 Olmedo.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR789_AOI01_DEL_MONIT01_v1.zip`, `EMSR789_AOI01_DEL_MONIT02_v1.zip`, `EMSR789_AOI01_DEL_MONIT03_v1.zip`, `EMSR789_AOI01_DEL_MONIT04_v1.zip`, `EMSR789_AOI01_DEL_MONIT05_v1.zip`, `EMSR789_AOI01_DEL_PRODUCT_v1.zip`, `EMSR789_AOI02_DEL_MONIT01_v2.zip`, `EMSR789_AOI02_DEL_MONIT02_v1.zip`, `EMSR789_AOI02_DEL_MONIT03_v1.zip`, `EMSR789_AOI02_DEL_MONIT04_v1.zip`, `EMSR789_AOI02_DEL_MONIT05_v1.zip`, `EMSR789_AOI02_DEL_PRODUCT_v2.zip`, `EMSR789_AOI05_DEL_MONIT01_v1.zip`, `EMSR789_AOI05_DEL_PRODUCT_v1.zip`, `EMSR789_AOI06_GRA_PRODUCT_v2.zip`, `EMSR789_AOI11_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 97; `areaOfInterestA` 16
- `product_type`: `GRA` 69; `DEL` 44
- `obj_type`: `Not Analysed` 63; `Image Footprint` 32; `<null>` 16; `Not Analysed - No data` 2
- `or_src_name`: `Pleiades-1A-1B` 66; `<null>` 16; `Sentinel-2` 14; `COSMO-SkyMed Second Generation` 8; `Sentinel-1` 4; `PAZ-1` 2; `COSMO-SkyMed` 2; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr789/emsr789-analysis-extent/emsr789-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR789](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR789' selects this activation's. Not in it: `imageFootprintA`.
