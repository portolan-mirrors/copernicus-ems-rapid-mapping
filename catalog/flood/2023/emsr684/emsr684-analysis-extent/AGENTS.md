# emsr684-analysis-extent: agent guide

EMSR684, Flood in Sweden (Sweden), activated 2023-08-15. AOIs: 01 Mora, 05 Marma, 06 Soderfors, 07 Tarnsjo, 08 Sundborn.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR684_AOI01_DEL_PRODUCT_v1.zip`, `EMSR684_AOI05_DEL_PRODUCT_v1.zip`, `EMSR684_AOI06_DEL_PRODUCT_v1.zip`, `EMSR684_AOI07_DEL_PRODUCT_v1.zip`, `EMSR684_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 13; `areaOfInterestA` 5
- `product_type`: `DEL` 18
- `obj_type`: `Image Footprint` 11; `<null>` 5; `Not Analysed - No data` 2
- `or_src_name`: `COSMO-SkyMed` 5; `<null>` 5; `Pleiades-1A-1B` 4; `RADARSAT-2` 2; `SPOT-6-7` 1; `ESRI World Imagery` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr684/emsr684-analysis-extent/emsr684-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR684](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR684' selects this activation's. Not in it: `imageFootprintA`.
