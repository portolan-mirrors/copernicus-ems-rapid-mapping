# emsr845-analysis-extent: agent guide

EMSR845, Flood in Mexico (Mexico), activated 2025-10-13. AOIs: 02 Cazones de Herrera, 03 Poza Rica, 05 Nuevo Necaxa, 06 Alamo Tuxpan.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR845_AOI02_GRA_PRODUCT_v1.zip`, `EMSR845_AOI03_GRA_PRODUCT_v1.zip`, `EMSR845_AOI05_GRA_PRODUCT_v1.zip`, `EMSR845_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 229; `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `GRA` 238; `DEL` 3
- `obj_type`: `Not Analysed` 229; `Image Footprint` 8; `<null>` 4
- `or_src_name`: `Legion` 147; `GeoEye-1` 85; `<null>` 4; `ESRI World Imagery` 2; `Sentinel-1` 1; `Sentinel-2` 1; `WorldView-2` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr845/emsr845-analysis-extent/emsr845-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR845](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR845' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
