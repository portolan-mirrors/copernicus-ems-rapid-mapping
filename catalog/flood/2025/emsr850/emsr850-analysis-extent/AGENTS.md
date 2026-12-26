# emsr850-analysis-extent: agent guide

EMSR850, Flood in  Albania (Albania), activated 2025-11-19. AOIs: 02 Gjirokaster, 03 Mamurras, 05 Novosele, 06 Kune Vain Tale.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR850_AOI02_DEL_PRODUCT_v2.zip`, `EMSR850_AOI03_DEL_PRODUCT_v1.zip`, `EMSR850_AOI03_GRA_PRODUCT_v1.zip`, `EMSR850_AOI05_DEL_PRODUCT_v1.zip`, `EMSR850_AOI05_GRA_PRODUCT_v1.zip`, `EMSR850_AOI06_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 87; `imageFootprintA` 16; `areaOfInterestA` 6
- `product_type`: `GRA` 93; `DEL` 16
- `obj_type`: `Not Analysed` 87; `Image Footprint` 12; `<null>` 6; `Not Analysed - No data` 4
- `or_src_name`: `PlanetScope` 89; `ICEYE` 7; `<null>` 6; `Sentinel-2` 4; `ESRI World Imagery` 2; `Sentinel-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr850/emsr850-analysis-extent/emsr850-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR850](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR850' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
