# emsr705-analysis-extent: agent guide

EMSR705, Flood in Tuscany region, Italy (Italy), activated 2023-11-03. AOIs: 01 Prato, 02 Fucecchio, 03 Pontedera, 04 Quarrata, 06 Montemurlo, 08 Orentano.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR705_AOI01_DEL_PRODUCT_v2.zip`, `EMSR705_AOI02_DEL_MONIT01_v3.zip`, `EMSR705_AOI02_DEL_PRODUCT_v3.zip`, `EMSR705_AOI03_DEL_MONIT01_v3.zip`, `EMSR705_AOI03_DEL_MONIT02_v3.zip`, `EMSR705_AOI03_DEL_PRODUCT_v3.zip`, `EMSR705_AOI04_GRA_PRODUCT_v1.zip`, `EMSR705_AOI06_GRA_PRODUCT_v2.zip`, `EMSR705_AOI08_DEL_MONIT01_v2.zip`, `EMSR705_AOI08_DEL_PRODUCT_v3.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 70; `areaOfInterestA` 10
- `product_type`: `GRA` 52; `DEL` 28
- `obj_type`: `Not Analysed` 46; `Image Footprint` 20; `<null>` 10; `Not Analysed - No data` 4
- `or_src_name`: `Pleiades-1A-1B` 48; `<null>` 10; `COSMO-SkyMed` 9; `ESRI World Imagery` 7; `Sentinel-1` 3; `Sentinel-2` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr705/emsr705-analysis-extent/emsr705-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR705](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR705' selects this activation's. Not in it: `imageFootprintA`.
