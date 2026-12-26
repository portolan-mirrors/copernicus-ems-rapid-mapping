# emsr841-analysis-extent: agent guide

EMSR841, Flood in Vasternorrland County, Sweden (Sweden), activated 2025-09-11. AOIs: 01 Gottne.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR841_AOI01_DEL_MONIT01_v1.zip`, `EMSR841_AOI01_DEL_MONIT02_v1.zip`, `EMSR841_AOI01_DEL_PRODUCT_v1.zip`, `EMSR841_AOI01_FEP_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 9; `areaOfInterestA` 4
- `product_type`: `DEL` 11; `FEP` 2
- `obj_type`: `Image Footprint` 7; `<null>` 4; `Not Analysed - No data` 2
- `or_src_name`: `<null>` 4; `COSMO-SkyMed Second Generation` 3; `ESRI World Imagery` 3; `Sentinel-1` 2; `ICEYE` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2025/emsr841/emsr841-analysis-extent/emsr841-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR841](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR841' selects this activation's. Not in it: `imageFootprintA`.
