# emsr687-observed-event: agent guide

EMSR687, Wildfire in Sterea Ellada Region, Greece (Greece), activated 2023-08-22. AOIs: 01 Prodromos-Kyriaki.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR687_AOI01_DEL_MONIT01_v2.zip`, `EMSR687_AOI01_DEL_PRODUCT_v1.zip`, `EMSR687_AOI01_FEP_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 12; `observedEventP` 10; `observedEventL` 1
- `product_type`: `DEL` 20; `FEP` 3
- `event_type`: `8-Wildfire` 23
- `obj_desc`: `Forest Fire` 23
- `notation`: `Burnt area` 12; `Active Flames` 10; `Fire Fronts` 1
- `det_method`: `Photo-interpretation` 23
- `dmg_src_name`: `Pleiades Neo` 16; `WorldView-3` 4; `Sentinel-3` 3

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr687/emsr687-observed-event/emsr687-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR687](../README.md).
- AOI outlines: `aoi_number` joins [emsr687-analysis-extent](../emsr687-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR687' selects these rows.
