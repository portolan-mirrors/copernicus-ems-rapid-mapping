# emsr661-analysis-extent: agent guide

EMSR661, Storm in Myanmar (Myanmar), activated 2023-05-12. AOIs: 01 Sittwe City, 02 Kyaukpyu, 03 Ponnagyun, 04 Maungdaw, 05 Kyauktaw, 06 Mrauk, 07 Myebon.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR661_AOI01_DEL_PRODUCT_v2.zip`, `EMSR661_AOI01_GRA_PRODUCT_v1.zip`, `EMSR661_AOI02_DEL_PRODUCT_v1.zip`, `EMSR661_AOI02_GRA_PRODUCT_v1.zip`, `EMSR661_AOI03_DEL_PRODUCT_v2.zip`, `EMSR661_AOI03_GRA_PRODUCT_v1.zip`, `EMSR661_AOI04_GRA_PRODUCT_v1.zip`, `EMSR661_AOI05_DEL_PRODUCT_v1.zip`, `EMSR661_AOI05_GRA_PRODUCT_v1.zip`, `EMSR661_AOI06_DEL_PRODUCT_v1.zip`, `EMSR661_AOI06_GRA_PRODUCT_v1.zip`, `EMSR661_AOI07_DEL_PRODUCT_v2.zip`, `EMSR661_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 62; `areaOfInterestA` 13
- `product_type`: `GRA` 57; `DEL` 18
- `obj_type`: `Not Analysed` 35; `Image Footprint` 27; `<null>` 13
- `or_src_name`: `Pleiades Neo` 36; `<null>` 15; `Pleiades-1A-1B` 10; `COSMO-SkyMed` 6; `Sentinel-2` 6; `WorldView-3` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr661/emsr661-analysis-extent/emsr661-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR661](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR661' selects this activation's. Not in it: `imageFootprintA`.
