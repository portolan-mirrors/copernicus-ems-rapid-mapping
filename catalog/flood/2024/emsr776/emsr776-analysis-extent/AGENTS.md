# emsr776-analysis-extent: agent guide

EMSR776, Flood in Panama (Panama), activated 2024-11-05. AOIs: 01 Tonosi.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR776_AOI01_DEL_MONIT01_v1.zip`, `EMSR776_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 4; `areaOfInterestA` 2
- `product_type`: `DEL` 6
- `obj_type`: `Image Footprint` 4; `<null>` 2
- `or_src_name`: `<null>` 2; `ESRI World Imagery` 2; `COSMO-SkyMed Second Generation` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr776/emsr776-analysis-extent/emsr776-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR776](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR776' selects this activation's. Not in it: `imageFootprintA`.
