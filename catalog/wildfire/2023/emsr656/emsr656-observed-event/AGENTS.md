# emsr656-observed-event: agent guide

EMSR656, Fire in Castellon and Teruel provinces, Spain (Spain), activated 2023-03-24. AOIs: 01 Villanueva de Viver.

Layers `observedEventP`, `observedEventA`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR656_AOI01_DEL_MONIT01_v1.zip`, `EMSR656_AOI01_DEL_MONIT02_v1.zip`, `EMSR656_AOI01_DEL_PRODUCT_v1.zip`, `EMSR656_AOI01_FEP_PRODUCT_v1.zip`, `EMSR656_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventP` 47; `observedEventA` 7; `observedEventL` 5
- `product_type`: `DEL` 54; `FEP` 4; `GRA` 1
- `event_type`: `8-Wildfire` 59
- `obj_desc`: `Forest Fire` 59
- `notation`: `Active Flames` 47; `Burnt area` 7; `Fire Fronts` 5
- `det_method`: `Photo-interpretation` 59
- `dmg_src_name`: `GeoEye-1` 32; `SPOT-6-7` 23; `Sentinel-3` 4

`notation` = `Active Flames` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr656/emsr656-observed-event/emsr656-observed-event.parquet')
WHERE "notation" = 'Active Flames'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR656](../README.md).
- AOI outlines: `aoi_number` joins [emsr656-analysis-extent](../emsr656-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR656' selects these rows.
