# emsr861-analysis-extent: agent guide

EMSR861, Storm Kristin and Flooding in Central Portugal, Galicia and Andalusia, Spain (Spain, Portugal), activated 2026-01-28. AOIs: 01 Cordoba, 02 Granada, 03 Mengibar, 04 Villacarrillo, 05 Coimbra, 07 Xinzo de Limia, 12 Jerez de la Frontera, 13 La Linea de la Concepcion, 14 Sevilla, 15 Marchena, 17 Badajoz, 18 Don Benito, 19 Piedrabuena, 20 Areeiras de Limia, 22 Cartajima, 23 Grazalema, 24 Jimera de Libar, 25 Alcala del Valle, 26 Coria, 27 Rio Tietar, 28 Huelva, 29 San Juan de Puerto, 30 Facinas, 31 Antequera, 32 Cadiz, 33 Benalup Casas Viejas.

Layers `imageFootprintA`, `areaOfInterestA`, `notAnalysedA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR861_AOI01_DEL_MONIT02_v1.zip`, `EMSR861_AOI01_DEL_MONIT03_v1.zip`, `EMSR861_AOI01_DEL_PRODUCT_v1.zip`, `EMSR861_AOI02_DEL_MONIT02_v1.zip`, `EMSR861_AOI02_DEL_MONIT03_v1.zip`, `EMSR861_AOI02_DEL_MONIT04_v1.zip`, `EMSR861_AOI02_DEL_PRODUCT_v1.zip`, `EMSR861_AOI03_DEL_MONIT02_v1.zip`, `EMSR861_AOI03_DEL_PRODUCT_v1.zip`, `EMSR861_AOI04_DEL_MONIT02_v1.zip`, `EMSR861_AOI05_DEL_PRODUCT_v1.zip`, `EMSR861_AOI07_DEL_MONIT01_v1.zip`, `EMSR861_AOI07_DEL_MONIT02_v1.zip`, `EMSR861_AOI07_DEL_MONIT03_v1.zip`, `EMSR861_AOI07_DEL_PRODUCT_v2.zip`, `EMSR861_AOI12_DEL_MONIT02_v2.zip`, `EMSR861_AOI12_DEL_MONIT03_v2.zip`, `EMSR861_AOI12_DEL_MONIT04_v2.zip`, `EMSR861_AOI12_DEL_MONIT05_v2.zip`, `EMSR861_AOI12_DEL_PRODUCT_v1.zip`, `EMSR861_AOI12_FEP_PRODUCT_v2.zip`, `EMSR861_AOI13_DEL_MONIT01_v1.zip`, `EMSR861_AOI13_DEL_MONIT02_v2.zip`, `EMSR861_AOI13_DEL_MONIT03_v1.zip`, `EMSR861_AOI13_DEL_MONIT04_v2.zip`, `EMSR861_AOI13_DEL_PRODUCT_v1.zip`, `EMSR861_AOI13_FEP_PRODUCT_v1.zip`, `EMSR861_AOI14_DEL_MONIT01_v1.zip`, `EMSR861_AOI14_DEL_MONIT02_v1.zip`, `EMSR861_AOI14_DEL_PRODUCT_v1.zip`, `EMSR861_AOI15_DEL_MONIT01_v1.zip`, `EMSR861_AOI15_DEL_MONIT02_v1.zip`, `EMSR861_AOI15_DEL_PRODUCT_v1.zip`, `EMSR861_AOI17_DEL_MONIT01_v1.zip`, `EMSR861_AOI17_DEL_PRODUCT_v1.zip`, `EMSR861_AOI18_DEL_MONIT01_v2.zip`, `EMSR861_AOI18_DEL_PRODUCT_v1.zip`, `EMSR861_AOI19_DEL_PRODUCT_v1.zip`, `EMSR861_AOI20_DEL_MONIT01_v1.zip`, `EMSR861_AOI20_DEL_PRODUCT_v1.zip`, `EMSR861_AOI22_GRA_PRODUCT_v1.zip`, `EMSR861_AOI23_GRA_PRODUCT_v1.zip`, `EMSR861_AOI24_GRA_PRODUCT_v1.zip`, `EMSR861_AOI25_GRA_PRODUCT_v1.zip`, `EMSR861_AOI26_DEL_MONIT01_v1.zip`, `EMSR861_AOI26_DEL_MONIT02_v1.zip`, `EMSR861_AOI26_DEL_MONIT03_v1.zip`, `EMSR861_AOI26_DEL_PRODUCT_v2.zip`, `EMSR861_AOI27_DEL_MONIT01_v1.zip`, `EMSR861_AOI27_DEL_PRODUCT_v1.zip`, `EMSR861_AOI28_DEL_PRODUCT_v1.zip`, `EMSR861_AOI29_DEL_PRODUCT_v1.zip`, `EMSR861_AOI30_DEL_PRODUCT_v1.zip`, `EMSR861_AOI31_DEL_PRODUCT_v3.zip`, `EMSR861_AOI32_DEL_PRODUCT_v3.zip`, `EMSR861_AOI33_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 131; `areaOfInterestA` 56; `notAnalysedA` 6
- `product_type`: `DEL` 170; `GRA` 19; `FEP` 4
- `obj_type`: `Image Footprint` 110; `<null>` 56; `Not Analysed - No data` 21; `Not Analysed` 6
- `or_src_name`: `<null>` 56; `Sentinel-2` 43; `Sentinel-1` 41; `ICEYE` 10; `Legion` 10; `RADARSAT-2` 6; `ESRI World Imagery` 6; `COSMO-SkyMed` 6; `COSMO-SkyMed Second Generation` 6; `PAZ-1` 3; `WorldView-3` 3; `TerraSAR-X` 1; `Not Applicable` 1; `Pleiades-1A-1B` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr861/emsr861-analysis-extent/emsr861-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR861](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR861' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
