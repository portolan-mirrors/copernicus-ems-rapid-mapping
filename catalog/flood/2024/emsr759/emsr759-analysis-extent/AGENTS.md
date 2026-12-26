# emsr759-analysis-extent: agent guide

EMSR759, Flood on the Danube in Hungary, Austria, and Slovakia (Hungary, Austria, Slovakia), activated 2024-09-14. AOIs: 01 Esztergom, 02 Komarno.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR759_AOI01_DEL_MONIT01_v1.zip`, `EMSR759_AOI01_DEL_PRODUCT_v1.zip`, `EMSR759_AOI02_DEL_MONIT01_v1.zip`, `EMSR759_AOI02_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 8; `areaOfInterestA` 4
- `product_type`: `DEL` 12
- `obj_type`: `Image Footprint` 8; `<null>` 4
- `or_src_name`: `Sentinel-2` 4; `<null>` 4; `GeoEye-1` 2; `Sentinel-1` 2

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2024/emsr759/emsr759-analysis-extent/emsr759-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR759](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR759' selects this activation's. Not in it: `imageFootprintA`.
