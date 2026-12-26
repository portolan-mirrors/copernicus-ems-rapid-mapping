# emsr777-analysis-extent: agent guide

EMSR777, Tropical Storm Sara in Belize (Belize), activated 2024-11-15. AOIs: 01 Belize City, 02 San Ignacio, 03 Benque, 04 Maskall, 05 Crooked Tree.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR777_AOI01_DEL_PRODUCT_v1.zip`, `EMSR777_AOI02_DEL_PRODUCT_v1.zip`, `EMSR777_AOI02_GRA_PRODUCT_v1.zip`, `EMSR777_AOI03_GRA_PRODUCT_v2.zip`, `EMSR777_AOI04_DEL_PRODUCT_v1.zip`, `EMSR777_AOI04_GRA_PRODUCT_v1.zip`, `EMSR777_AOI05_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 128; `areaOfInterestA` 7
- `product_type`: `DEL` 96; `GRA` 39
- `obj_type`: `Not Analysed` 111; `Image Footprint` 17; `<null>` 7
- `or_src_name`: `WorldView-2` 84; `WorldView-3` 28; `<null>` 7; `GeoEye-1` 4; `Pleiades Neo` 4; `Sentinel-2` 2; `Pleiades-1A-1B` 2; `ESRI World Imagery` 1; `Sentinel-1` 1; `COSMO-SkyMed Second Generation` 1; `COSMO-SkyMed` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/storm/2024/emsr777/emsr777-analysis-extent/emsr777-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR777](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR777' selects this activation's. Not in it: `imageFootprintA`.
