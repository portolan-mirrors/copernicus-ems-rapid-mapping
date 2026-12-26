# emsr894-observed-event: agent guide

EMSR894, Wildfire in Fontainebleau, France (France), activated 2026-07-13. AOIs: 01 Fontainebleau.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR894_AOI01_DEL_MONIT01_v1.zip`, `EMSR894_AOI01_DEL_PRODUCT_v2.zip`, `EMSR894_AOI01_FEP_PRODUCT_v1.zip`, `EMSR894_AOI01_GRA_MONIT01_v1.zip`, `EMSR894_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 5,612; `observedEventP` 56; `observedEventL` 14
- `product_type`: `DEL` 5,173; `FEP` 337; `GRA` 172
- `event_type`: `8-Wildfire` 5,682
- `obj_desc`: `Forest Fire` 5,682
- `notation`: `Burnt area` 5,612; `Active Flames` 56; `Fire Fronts` 14
- `det_method`: `Semi-automatic extraction` 5,612; `Photo-interpretation` 70
- `dmg_src_name`: `Legion` 5,090; `Sentinel-2` 337; `GeoSat-2` 255

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr894/emsr894-observed-event/emsr894-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR894](../README.md).
- AOI outlines: `aoi_number` joins [emsr894-analysis-extent](../emsr894-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR894' selects these rows.
