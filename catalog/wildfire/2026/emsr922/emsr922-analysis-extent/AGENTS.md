# emsr922-analysis-extent: agent guide

EMSR922, Wildfire in Montenegro and Bosnia and Herzegovina (Bosnia and Herzegovina, Montenegro), activated 2026-08-15. AOIs: 01 Strasevina, 02 Gjerana, 03 Maganik i Velje duboko, 04 Klopot Momce i Krzanja, 05 Krstac.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR922_AOI01_DEL_MONIT01_v1.zip`, `EMSR922_AOI01_DEL_MONIT02_v2.zip`, `EMSR922_AOI01_DEL_MONIT03_v2.zip`, `EMSR922_AOI01_DEL_MONIT04_v1.zip`, `EMSR922_AOI01_DEL_MONIT05_v1.zip`, `EMSR922_AOI01_DEL_MONIT06_v2.zip`, `EMSR922_AOI01_DEL_MONIT07_v1.zip`, `EMSR922_AOI01_DEL_MONIT08_v1.zip`, `EMSR922_AOI01_DEL_MONIT09_v1.zip`, `EMSR922_AOI01_DEL_MONIT10_v1.zip`, `EMSR922_AOI01_DEL_MONIT11_v1.zip`, `EMSR922_AOI01_DEL_MONIT12_v1.zip`, `EMSR922_AOI01_DEL_MONIT13_v1.zip`, `EMSR922_AOI01_DEL_MONIT14_v1.zip`, `EMSR922_AOI01_DEL_MONIT15_v1.zip`, `EMSR922_AOI01_DEL_MONIT16_v1.zip`, `EMSR922_AOI01_DEL_MONIT17_v1.zip`, `EMSR922_AOI01_DEL_MONIT18_v1.zip`, `EMSR922_AOI01_DEL_MONIT19_v1.zip`, `EMSR922_AOI01_DEL_MONIT20_v1.zip`, `EMSR922_AOI01_DEL_MONIT21_v1.zip`, `EMSR922_AOI01_DEL_MONIT22_v1.zip`, `EMSR922_AOI01_DEL_PRODUCT_v1.zip`, `EMSR922_AOI02_DEL_MONIT01_v1.zip`, `EMSR922_AOI02_DEL_MONIT02_v1.zip`, `EMSR922_AOI02_DEL_PRODUCT_v1.zip`, `EMSR922_AOI02_FEP_PRODUCT_v1.zip`, `EMSR922_AOI02_GRA_PRODUCT_v1.zip`, `EMSR922_AOI03_DEL_MONIT01_v1.zip`, `EMSR922_AOI03_DEL_MONIT02_v1.zip`, `EMSR922_AOI03_DEL_MONIT03_v1.zip`, `EMSR922_AOI03_DEL_MONIT04_v1.zip`, `EMSR922_AOI03_DEL_MONIT05_v1.zip`, `EMSR922_AOI03_DEL_MONIT06_v1.zip`, `EMSR922_AOI03_DEL_MONIT07_v1.zip`, `EMSR922_AOI03_DEL_MONIT08_v1.zip`, `EMSR922_AOI03_DEL_MONIT09_v1.zip`, `EMSR922_AOI03_DEL_MONIT10_v1.zip`, `EMSR922_AOI03_DEL_PRODUCT_v1.zip`, `EMSR922_AOI03_FEP_PRODUCT_v1.zip`, `EMSR922_AOI04_DEL_MONIT01_v1.zip`, `EMSR922_AOI04_DEL_MONIT02_v1.zip`, `EMSR922_AOI04_DEL_MONIT03_v1.zip`, `EMSR922_AOI04_DEL_MONIT04_v1.zip`, `EMSR922_AOI04_DEL_MONIT05_v1.zip`, `EMSR922_AOI04_DEL_MONIT06_v1.zip`, `EMSR922_AOI04_DEL_MONIT07_v1.zip`, `EMSR922_AOI04_DEL_PRODUCT_v1.zip`, `EMSR922_AOI04_FEP_PRODUCT_v1.zip`, `EMSR922_AOI04_GRA_MONIT01_v1.zip`, `EMSR922_AOI04_GRA_PRODUCT_v1.zip`, `EMSR922_AOI05_DEL_MONIT01_v1.zip`, `EMSR922_AOI05_DEL_MONIT02_v1.zip`, `EMSR922_AOI05_DEL_MONIT03_v1.zip`, `EMSR922_AOI05_DEL_MONIT04_v1.zip`, `EMSR922_AOI05_DEL_MONIT05_v1.zip`, `EMSR922_AOI05_DEL_MONIT06_v1.zip`, `EMSR922_AOI05_DEL_MONIT07_v1.zip`, `EMSR922_AOI05_DEL_MONIT08_v1.zip`, `EMSR922_AOI05_DEL_MONIT09_v1.zip`, `EMSR922_AOI05_DEL_MONIT10_v1.zip`, `EMSR922_AOI05_DEL_MONIT11_v1.zip`, `EMSR922_AOI05_DEL_PRODUCT_v2.zip`, `EMSR922_AOI05_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 21,198; `imageFootprintA` 140; `areaOfInterestA` 63
- `product_type`: `DEL` 21,221; `FEP` 171; `GRA` 9
- `obj_type`: `Not Analysed` 21,198; `Image Footprint` 129; `<null>` 63; `Not Analysed - No data` 11
- `or_src_name`: `Legion` 14,517; `WorldView-3` 4,526; `<null>` 1,317; `Sentinel-2` 587; `Not Applicable` 426; `WorldView-2` 19; `SPOT-6-7` 6; `ESRI World Imagery` 2; `GeoSat-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr922/emsr922-analysis-extent/emsr922-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR922](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR922' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
