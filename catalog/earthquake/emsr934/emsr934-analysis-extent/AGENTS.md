# emsr934-analysis-extent: agent guide

EMSR934, Earthquake in Los Santos, Panama (Panama), activated 2026-10-09. AOIs: 03 Santiago de Veraguas, 05 Tonosí, 06 Penonomé, 08 Llano de Piedras.

Layers `notAnalysedA`, `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR934_AOI03_GRA_PRODUCT_v1.zip`, `EMSR934_AOI05_GRA_PRODUCT_v1.zip`, `EMSR934_AOI06_GRA_PRODUCT_v2.zip`, `EMSR934_AOI08_GRA_MONIT01_v1.zip`, `EMSR934_AOI08_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `notAnalysedA` 20; `imageFootprintA` 10; `areaOfInterestA` 5
- `product_type`: `GRA` 35
- `obj_type`: `Not Analysed` 20; `Image Footprint` 10; `<null>` 5
- `or_src_name`: `Pleiades Neo` 24; `<null>` 5; `ESRI World Imagery` 3; `Pleiades-1A-1B` 2; `GeoEye-1` 1

`source_layer` = `notAnalysedA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr934/emsr934-analysis-extent/emsr934-analysis-extent.parquet')
WHERE "source_layer" = 'notAnalysedA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR934](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR934' selects this activation's. Not in it: `notAnalysedA`, `imageFootprintA`.
