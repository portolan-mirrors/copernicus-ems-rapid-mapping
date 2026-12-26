# emsr676-analysis-extent: agent guide

EMSR676, Wildfire in Aigio, Peloponnese, Greece (Greece), activated 2023-07-24. AOIs: 01 Aigio.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR676_AOI01_DEL_PRODUCT_v1.zip`, `EMSR676_AOI01_FEP_PRODUCT_v1.zip`, `EMSR676_AOI01_GRA_MONIT01_v1.zip`, `EMSR676_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 7; `areaOfInterestA` 4
- `product_type`: `GRA` 6; `DEL` 3; `FEP` 2
- `obj_type`: `Image Footprint` 7; `<null>` 4
- `or_src_name`: `<null>` 4; `Sentinel-2` 2; `ESRI World Imagery` 2; `SPOT-6-7` 1; `Pleiades-1A-1B` 1; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr676/emsr676-analysis-extent/emsr676-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR676](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR676' selects this activation's. Not in it: `imageFootprintA`.
