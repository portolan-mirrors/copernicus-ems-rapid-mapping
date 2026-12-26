# emsr939-analysis-extent: agent guide

EMSR939, Flood in Manabi, Ecuador (Ecuador), activated 2026-12-07. AOIs: 01 San Vicente.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR939_AOI01_DEL_PRODUCT_v1.zip`, `EMSR939_AOI01_GRA_MONIT01_v1.zip`, `EMSR939_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 119; `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `GRA` 89; `DEL` 39
- `obj_type`: `Not Analysed` 119; `Image Footprint` 6; `<null>` 3
- `or_src_name`: `Not Applicable` 51; `PlanetScope` 37; `WorldView-3` 33; `Pleiades-1A-1B` 3; `<null>` 3; `Pleiades Neo` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr939/emsr939-analysis-extent/emsr939-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR939](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR939' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
