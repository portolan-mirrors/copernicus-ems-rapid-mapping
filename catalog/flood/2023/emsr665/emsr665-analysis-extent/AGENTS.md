# emsr665-analysis-extent: agent guide

EMSR665, Flood in Bosnia and Herzegovina (Bosnia and Herzegovina), activated 2023-05-17. AOIs: 01 Prijedor, 02 Bihac.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR665_AOI01_DEL_PRODUCT_v1.zip`, `EMSR665_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 2
- `product_type`: `DEL` 10
- `obj_type`: `Image Footprint` 4; `Not Analysed - No data` 4; `<null>` 2
- `or_src_name`: `RADARSAT-2` 3; `COSMO-SkyMed` 3; `Sentinel-2` 2; `<null>` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr665/emsr665-analysis-extent/emsr665-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR665](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR665' selects this activation's. Not in it: `imageFootprintA`.
