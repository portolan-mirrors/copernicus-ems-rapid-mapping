# emsr912-analysis-extent: agent guide

EMSR912, Volcano eruption in Guatemala (Guatemala), activated 2026-08-05. AOIs: 01 El Fuego.

Layers `imageFootprintA`, `notAnalysedA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR912_AOI01_DEL_MONIT01_v1.zip`, `EMSR912_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `notAnalysedA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 13
- `obj_type`: `Image Footprint` 7; `Not Analysed` 4; `<null>` 2
- `or_src_name`: `Legion` 7; `<null>` 2; `SPOT-6-7` 2; `COSMO-SkyMed Second Generation` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/volcanic-activity/emsr912/emsr912-analysis-extent/emsr912-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR912](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../combined/areas-of-interest/README.md); `activation` = 'EMSR912' selects this activation's. Not in it: `imageFootprintA`, `notAnalysedA`.
