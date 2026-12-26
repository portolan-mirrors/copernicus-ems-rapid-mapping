# emsr687-analysis-extent: agent guide

EMSR687, Wildfire in Sterea Ellada Region, Greece (Greece), activated 2023-08-22. AOIs: 01 Prodromos-Kyriaki.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR687_AOI01_DEL_MONIT01_v2.zip`, `EMSR687_AOI01_DEL_PRODUCT_v1.zip`, `EMSR687_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 223; `areaOfInterestA` 3
- `product_type`: `DEL` 224; `FEP` 2
- `obj_type`: `Not Analysed` 218; `Image Footprint` 5; `<null>` 3
- `or_src_name`: `Pleiades Neo` 219; `<null>` 3; `Sentinel-2` 2; `WorldView-3` 1; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr687/emsr687-analysis-extent/emsr687-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR687](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR687' selects this activation's. Not in it: `imageFootprintA`.
