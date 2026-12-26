# emsr679-analysis-extent: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_DEL_PRODUCT_v1.zip`, `EMSR679_AOI01_FEP_PRODUCT_v1.zip`, `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 6; `areaOfInterestA` 3
- `product_type`: `GRA` 4; `DEL` 3; `FEP` 2
- `obj_type`: `Image Footprint` 6; `<null>` 3
- `or_src_name`: `<null>` 3; `GeoEye-1` 3; `ESRI World Imagery` 2; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-analysis-extent/emsr679-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR679' selects this activation's. Not in it: `imageFootprintA`.
