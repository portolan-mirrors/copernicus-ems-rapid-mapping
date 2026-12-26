# emsr852-analysis-extent: agent guide

EMSR852, Wildfire in New Caledonia (France, New Caledonia), activated 2025-12-07. AOIs: 01 Isle of Pines.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR852_AOI01_DEL_MONIT01_v1.zip`, `EMSR852_AOI01_DEL_PRODUCT_v1.zip`, `EMSR852_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 315; `imageFootprintA` 7; `areaOfInterestA` 3
- `product_type`: `DEL` 322; `GRA` 3
- `obj_type`: `Not Analysed` 315; `Image Footprint` 6; `<null>` 3; `Not Analysed - No data` 1
- `or_src_name`: `GeoSat-2` 190; `PlanetScope` 128; `<null>` 3; `Sentinel-2` 3; `Legion` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2025/emsr852/emsr852-analysis-extent/emsr852-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR852](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR852' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
