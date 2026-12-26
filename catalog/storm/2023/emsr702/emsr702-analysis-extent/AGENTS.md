# emsr702-analysis-extent: agent guide

EMSR702, Tropical Cyclone LOLA in Vanuatu and Solomon Islands (Vanuatu), activated 2023-10-24. AOIs: 02 Walarano, 03 Tikopia, 04 Utupua, 05 Nendo, 08 Maewo, 10 Leviamp, 12 Lakatori, 13 Pentecoste, 14 Ambrym.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR702_AOI02_GRA_PRODUCT_v1.zip`, `EMSR702_AOI03_GRA_MONIT01_v3.zip`, `EMSR702_AOI04_GRA_PRODUCT_v1.zip`, `EMSR702_AOI05_GRA_MONIT01_v2.zip`, `EMSR702_AOI05_GRA_PRODUCT_v2.zip`, `EMSR702_AOI08_GRA_PRODUCT_v1.zip`, `EMSR702_AOI10_GRA_PRODUCT_v2.zip`, `EMSR702_AOI12_GRA_PRODUCT_v1.zip`, `EMSR702_AOI13_GRA_MONIT01_v1.zip`, `EMSR702_AOI13_GRA_PRODUCT_v2.zip`, `EMSR702_AOI14_GRA_MONIT01_v1.zip`, `EMSR702_AOI14_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 785; `areaOfInterestA` 12
- `product_type`: `GRA` 797
- `obj_type`: `Not Analysed` 738; `Image Footprint` 38; `<null>` 12; `Not Analysed - No data` 9
- `or_src_name`: `Pleiades-1A-1B` 414; `WorldView-2` 122; `Not Applicable` 122; `GeoEye-1` 89; `Pleiades Neo` 20; `<null>` 15; `Pleiades-Neo` 13; `ESRI World Imagery` 1; `WorldView-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2023/emsr702/emsr702-analysis-extent/emsr702-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR702](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR702' selects this activation's. Not in it: `imageFootprintA`.
