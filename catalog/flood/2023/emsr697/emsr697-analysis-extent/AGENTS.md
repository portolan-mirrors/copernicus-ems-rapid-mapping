# emsr697-analysis-extent: agent guide

EMSR697, Flood in Thessaly and Sterea Ellada regions, Greece (Greece), activated 2023-09-26. AOIs: 01 Lamia, 04 Istiaia.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR697_AOI01_DEL_PRODUCT_v3.zip`, `EMSR697_AOI04_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `Sentinel-2` 2; `COSMO-SkyMed` 1; `PAZ-1` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr697/emsr697-analysis-extent/emsr697-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR697](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR697' selects this activation's. Not in it: `imageFootprintA`.
