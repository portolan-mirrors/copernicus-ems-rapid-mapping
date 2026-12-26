# emsr877-analysis-extent: agent guide

EMSR877, Public Event in Burgenland, Austria (Austria), activated 2026-05-26. AOIs: 01 Pannonia Fields II.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR877_AOI01_GRA_MONIT01_v2.zip`, `EMSR877_AOI01_GRA_MONIT02_v2.zip`, `EMSR877_AOI01_GRA_MONIT03_v1.zip`, `EMSR877_AOI01_GRA_MONIT04_v1.zip`, `EMSR877_AOI01_GRA_MONIT05_v2.zip`, `EMSR877_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 25; `imageFootprintA` 13; `areaOfInterestA` 6
- `product_type`: `GRA` 44
- `obj_type`: `Not Analysed` 25; `Image Footprint` 13; `<null>` 6
- `or_src_name`: `Pleiades Neo` 38; `<null>` 6

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/other/emsr877/emsr877-analysis-extent/emsr877-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR877](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR877' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
