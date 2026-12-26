# emsr797-analysis-extent: agent guide

EMSR797, Flood in northern Bosnia-Herzegovina (Bosnia and Herzegovina), activated 2025-03-27. AOIs: 01 Kotor Varos, 02 Stanari, 03 Teslic.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR797_AOI01_DEL_MONIT01_v2.zip`, `EMSR797_AOI01_DEL_PRODUCT_v2.zip`, `EMSR797_AOI02_DEL_MONIT01_v1.zip`, `EMSR797_AOI02_DEL_PRODUCT_v1.zip`, `EMSR797_AOI03_DEL_MONIT01_v1.zip`, `EMSR797_AOI03_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 12; `areaOfInterestA` 6
- `product_type`: `DEL` 18
- `obj_type`: `Image Footprint` 12; `<null>` 6
- `or_src_name`: `<null>` 6; `Sentinel-2` 6; `COSMO-SkyMed` 3; `PAZ-1` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr797/emsr797-analysis-extent/emsr797-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR797](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR797' selects this activation's. Not in it: `imageFootprintA`.
