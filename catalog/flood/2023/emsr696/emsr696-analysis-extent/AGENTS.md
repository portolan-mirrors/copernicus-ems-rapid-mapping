# emsr696-analysis-extent: agent guide

EMSR696, Flood in Libya (Libya), activated 2023-09-12. AOIs: 01 Derna, 02 Benghazi, 03 Al Marj, 04 Al Bayda, 05 Shahat, 07 Susah.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR696_AOI01_GRA_PRODUCT_v1.zip`, `EMSR696_AOI02_GRA_PRODUCT_v2.zip`, `EMSR696_AOI03_GRA_PRODUCT_v2.zip`, `EMSR696_AOI04_GRA_PRODUCT_v1.zip`, `EMSR696_AOI05_GRA_PRODUCT_v1.zip`, `EMSR696_AOI07_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 91; `areaOfInterestA` 6
- `product_type`: `GRA` 97
- `obj_type`: `Not Analysed` 77; `Image Footprint` 14; `<null>` 6
- `or_src_name`: `Pleiades-1A-1B` 42; `GeoEye-1` 32; `WorldView-2` 12; `<null>` 6; `ESRI World Imagery` 4; `Other` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr696/emsr696-analysis-extent/emsr696-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR696](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR696' selects this activation's. Not in it: `imageFootprintA`.
