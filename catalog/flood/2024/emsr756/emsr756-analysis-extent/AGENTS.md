# emsr756-analysis-extent: agent guide

EMSR756, Flood in South West Poland (Poland, Czechia), activated 2024-09-13. AOIs: 01 Swidnica, 02 Jelenia Gora, 03 Nysa, 04 Raciborz, 05 Ostrava, 06 Wroclaw, 07 Scinawa, 08 Glogow, 09 Boleslawiec, 10 Nowogrod Bobrzanski, 11 Krosno Odrzanskie, 13 Klodzko, 14 Bystrzyca Klodzca, 15 Paczkow, 16 Nysa city, 17 Kamieniec Zabkowicki, 18 Ladek Zdroj, 19 Stronie Slaskie, 20 Glucholazy.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR756_AOI01_DEL_MONIT01_v1.zip`, `EMSR756_AOI01_DEL_MONIT02_v1.zip`, `EMSR756_AOI01_DEL_PRODUCT_v1.zip`, `EMSR756_AOI02_DEL_MONIT01_v1.zip`, `EMSR756_AOI02_DEL_MONIT02_v1.zip`, `EMSR756_AOI02_DEL_PRODUCT_v2.zip`, `EMSR756_AOI03_DEL_MONIT01_v1.zip`, `EMSR756_AOI03_DEL_MONIT02_v1.zip`, `EMSR756_AOI03_DEL_PRODUCT_v1.zip`, `EMSR756_AOI04_DEL_MONIT01_v1.zip`, `EMSR756_AOI04_DEL_MONIT02_v1.zip`, `EMSR756_AOI04_DEL_PRODUCT_v1.zip`, `EMSR756_AOI05_DEL_MONIT01_v1.zip`, `EMSR756_AOI05_DEL_MONIT02_v1.zip`, `EMSR756_AOI05_DEL_PRODUCT_v1.zip`, `EMSR756_AOI06_DEL_MONIT01_v1.zip`, `EMSR756_AOI06_DEL_PRODUCT_v1.zip`, `EMSR756_AOI07_DEL_MONIT01_v1.zip`, `EMSR756_AOI07_DEL_PRODUCT_v1.zip`, `EMSR756_AOI08_DEL_MONIT01_v1.zip`, `EMSR756_AOI08_DEL_PRODUCT_v3.zip`, `EMSR756_AOI09_DEL_PRODUCT_v1.zip`, `EMSR756_AOI10_DEL_PRODUCT_v1.zip`, `EMSR756_AOI11_DEL_PRODUCT_v1.zip`, `EMSR756_AOI13_GRA_PRODUCT_v1.zip`, `EMSR756_AOI14_GRA_PRODUCT_v1.zip`, `EMSR756_AOI15_GRA_MONIT01_v1.zip`, `EMSR756_AOI15_GRA_PRODUCT_v1.zip`, `EMSR756_AOI16_GRA_PRODUCT_v1.zip`, `EMSR756_AOI17_GRA_PRODUCT_v1.zip`, `EMSR756_AOI18_GRA_PRODUCT_v1.zip`, `EMSR756_AOI19_GRA_MONIT01_v1.zip`, `EMSR756_AOI19_GRA_PRODUCT_v1.zip`, `EMSR756_AOI20_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 192; `areaOfInterestA` 34
- `product_type`: `GRA` 141; `DEL` 85
- `obj_type`: `Not Analysed` 112; `Image Footprint` 67; `<null>` 34; `Not Analysed - No data` 11; `1` 2
- `or_src_name`: `GeoEye-1` 96; `<null>` 34; `Sentinel-2` 31; `WorldView-3` 26; `PAZ-1` 11; `PlanetScope` 9; `Sentinel-1` 7; `COSMO-SkyMed Second Generation` 5; `COSMO-SkyMed` 2; `ESRI World Imagery` 2; `Not Applicable` 2; `RADARSAT-2` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr756/emsr756-analysis-extent/emsr756-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR756](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR756' selects this activation's. Not in it: `imageFootprintA`.
