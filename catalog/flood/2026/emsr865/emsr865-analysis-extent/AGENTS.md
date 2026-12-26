# emsr865-analysis-extent: agent guide

EMSR865, Flood in Cordoba, Colombia (Colombia), activated 2026-02-11. AOIs: 01 Monterìa.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR865_AOI01_DEL_MONIT01_v1.zip`, `EMSR865_AOI01_DEL_MONIT02_v1.zip`, `EMSR865_AOI01_DEL_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `DEL` 9
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `Sentinel-1` 3; `Sentinel-2` 3; `<null>` 3

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2026/emsr865/emsr865-analysis-extent/emsr865-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR865](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR865' selects this activation's. Not in it: `imageFootprintA`.
