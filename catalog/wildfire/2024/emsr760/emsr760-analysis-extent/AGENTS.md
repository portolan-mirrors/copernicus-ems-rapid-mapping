# emsr760-analysis-extent: agent guide

EMSR760, Wildfire in Portugal (Portugal), activated 2024-09-16. AOIs: 01 Sever do Vouga, 02 Regiao Norte e Centro, 03 Regiao Centro, 04 Regiao Norte.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR760_AOI01_DEL_MONIT01_v1.zip`, `EMSR760_AOI01_DEL_MONIT02_v1.zip`, `EMSR760_AOI01_DEL_MONIT03_v1.zip`, `EMSR760_AOI01_DEL_PRODUCT_v1.zip`, `EMSR760_AOI02_DEL_MONIT01_v1.zip`, `EMSR760_AOI02_DEL_MONIT02_v1.zip`, `EMSR760_AOI02_DEL_PRODUCT_v1.zip`, `EMSR760_AOI03_DEL_MONIT01_v1.zip`, `EMSR760_AOI03_DEL_PRODUCT_v1.zip`, `EMSR760_AOI04_DEL_MONIT01_v1.zip`, `EMSR760_AOI04_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 1,646; `areaOfInterestA` 11
- `product_type`: `DEL` 1,657
- `obj_type`: `Not Analysed` 1,619; `Image Footprint` 25; `<null>` 11; `Not Analysed - No data` 2
- `or_src_name`: `Not Applicable` 639; `WorldView-3` 548; `WorldView-2` 306; `GeoEye-1` 140; `Sentinel-2` 11; `<null>` 11; `SPOT-6-7` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr760/emsr760-analysis-extent/emsr760-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR760](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR760' selects this activation's. Not in it: `imageFootprintA`.
