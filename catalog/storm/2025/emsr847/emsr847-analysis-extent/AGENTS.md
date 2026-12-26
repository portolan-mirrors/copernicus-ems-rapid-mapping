# emsr847-analysis-extent: agent guide

EMSR847, Tropical Cyclone Melissa in the Caribbean (Haiti, Cuba, Jamaica), activated 2025-10-26. AOIs: 01 Kingston, 02 Portmore, 03 Morant Bay, 04 Fairy Hills, 13 Santiago de Cuba, 14 Guantanamo, 15 West Jamaica, 16 Big Woods, 17 Bull Savanna, 18 Montego Bay, 19 Savanna la Mar, 20 Negril, 21 Black River, 23 Bayamo, 24 Holguin, 25 Jiguani, 26 Arlington, 27 Santa Cruz, 28 Top Hill, 29 Bartons, 30 Darliston, 31 Albert Town, 32 St Anns Bay, 33 Gayle, 34 Port Antonio, 35 Mandeville, 36 Orange Bay, 37 Pondside, 38 Belmont, 39 White House.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR847_AOI01_GRA_PRODUCT_v1.zip`, `EMSR847_AOI01_REF_PRODUCT_v1.zip`, `EMSR847_AOI02_REF_PRODUCT_v1.zip`, `EMSR847_AOI03_REF_PRODUCT_v1.zip`, `EMSR847_AOI04_REF_PRODUCT_v1.zip`, `EMSR847_AOI13_GRA_MONIT01_v1.zip`, `EMSR847_AOI13_GRA_PRODUCT_v1.zip`, `EMSR847_AOI14_DEL_PRODUCT_v1.zip`, `EMSR847_AOI15_DEL_PRODUCT_v2.zip`, `EMSR847_AOI16_GRA_MONIT01_v1.zip`, `EMSR847_AOI16_GRA_MONIT02_v1.zip`, `EMSR847_AOI16_GRA_PRODUCT_v1.zip`, `EMSR847_AOI17_GRA_MONIT01_v2.zip`, `EMSR847_AOI17_GRA_MONIT02_v1.zip`, `EMSR847_AOI17_GRA_PRODUCT_v1.zip`, `EMSR847_AOI18_GRA_MONIT01_v1.zip`, `EMSR847_AOI18_GRA_PRODUCT_v1.zip`, `EMSR847_AOI19_GRA_MONIT01_v1.zip`, `EMSR847_AOI19_GRA_PRODUCT_v1.zip`, `EMSR847_AOI20_GRA_MONIT01_v2.zip`, `EMSR847_AOI20_GRA_MONIT02_v1.zip`, `EMSR847_AOI20_GRA_PRODUCT_v1.zip`, `EMSR847_AOI21_GRA_PRODUCT_v1.zip`, `EMSR847_AOI23_GRA_PRODUCT_v1.zip`, `EMSR847_AOI24_GRA_MONIT01_v1.zip`, `EMSR847_AOI24_GRA_PRODUCT_v1.zip`, `EMSR847_AOI25_GRA_PRODUCT_v1.zip`, `EMSR847_AOI26_GRA_MONIT01_v1.zip`, `EMSR847_AOI26_GRA_MONIT02_v1.zip`, `EMSR847_AOI26_GRA_PRODUCT_v1.zip`, `EMSR847_AOI27_GRA_MONIT01_v1.zip`, `EMSR847_AOI27_GRA_PRODUCT_v2.zip`, `EMSR847_AOI28_GRA_PRODUCT_v2.zip`, `EMSR847_AOI29_GRA_MONIT01_v1.zip`, `EMSR847_AOI29_GRA_PRODUCT_v1.zip`, `EMSR847_AOI30_GRA_MONIT01_v1.zip`, `EMSR847_AOI30_GRA_PRODUCT_v1.zip`, `EMSR847_AOI31_GRA_MONIT01_v1.zip`, `EMSR847_AOI31_GRA_PRODUCT_v1.zip`, `EMSR847_AOI32_GRA_MONIT01_v1.zip`, `EMSR847_AOI32_GRA_PRODUCT_v1.zip`, `EMSR847_AOI33_GRA_PRODUCT_v1.zip`, `EMSR847_AOI34_GRA_PRODUCT_v1.zip`, `EMSR847_AOI35_GRA_PRODUCT_v1.zip`, `EMSR847_AOI36_GRA_PRODUCT_v1.zip`, `EMSR847_AOI37_GRA_MONIT01_v1.zip`, `EMSR847_AOI37_GRA_PRODUCT_v1.zip`, `EMSR847_AOI38_GRA_PRODUCT_v1.zip`, `EMSR847_AOI39_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 1,888; `imageFootprintA` 129; `areaOfInterestA` 49
- `product_type`: `GRA` 2,048; `REF` 10; `DEL` 8
- `obj_type`: `Not Analysed` 1,888; `Image Footprint` 116; `<null>` 49; `Not Analysed - No data` 13
- `or_src_name`: `GeoEye-1` 558; `Not Applicable` 314; `WorldView-2` 309; `Pleiades Neo` 306; `Pleiades-1A-1B` 276; `Legion` 162; `WorldView-3` 75; `<null>` 49; `ESRI World Imagery` 10; `Sentinel-2` 3; `RADARSAT-2` 2; `GeoSat-2` 1; `PAZ-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2025/emsr847/emsr847-analysis-extent/emsr847-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR847](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR847' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
