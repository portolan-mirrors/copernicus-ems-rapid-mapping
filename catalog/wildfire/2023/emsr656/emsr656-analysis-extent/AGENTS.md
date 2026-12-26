# emsr656-analysis-extent: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `imageFootprintA`, `areaOfInterestA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_DEL_MONIT01_v1.zip`, `EMSR656_AOI01_DEL_MONIT02_v1.zip`, `EMSR656_AOI01_DEL_PRODUCT_v1.zip`, `EMSR656_AOI01_FEP_PRODUCT_v1.zip`, `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `imageFootprintA` 22; `areaOfInterestA` 5
- `product_type`: `DEL` 20; `GRA` 5; `FEP` 2
- `obj_type`: `Image Footprint` 12; `Not Analysed - No data` 10; `<null>` 5
- `or_src_name`: `SPOT-6-7` 12; `GeoEye-1` 6; `<null>` 5; `Sentinel-2` 3; `Sentinel-3` 1

`source_layer` = `imageFootprintA` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-analysis-extent/emsr656-analysis-extent.parquet')
WHERE "source_layer" = 'imageFootprintA'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- All activations' `areaOfInterestA` rows: [combined/areas-of-interest](../../../../combined/areas-of-interest/README.md); `activation` = 'EMSR656' selects this activation's. Not in it: `imageFootprintA`.
