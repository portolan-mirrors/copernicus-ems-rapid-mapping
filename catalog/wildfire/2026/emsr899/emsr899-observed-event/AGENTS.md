# emsr899-observed-event: agent guide

EMSR899, Wildfire in Saumos, France (France), activated 2026-07-22. AOIs: 01 Le Porge.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR899_AOI01_DEL_MONIT01_v2.zip`, `EMSR899_AOI01_DEL_MONIT02_v1.zip`, `EMSR899_AOI01_DEL_PRODUCT_v1.zip`, `EMSR899_AOI01_GRA_MONIT01_v2.zip`, `EMSR899_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 20,083; `observedEventP` 471; `observedEventL` 119
- `product_type`: `GRA` 13,239; `DEL` 7,434
- `event_type`: `8-Wildfire` 20,673
- `obj_desc`: `Forest Fire` 12,579; `Land fire: Brush, bush, Pasture` 8,094
- `notation`: `Burnt area` 20,083; `Active Flames` 471; `Fire Fronts` 119
- `det_method`: `Semi-automatic extraction` 20,083; `Photo-interpretation` 590
- `dmg_src_name`: `Legion` 18,204; `Sentinel-2` 2,469

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2026/emsr899/emsr899-observed-event/emsr899-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR899](../README.md).
- AOI outlines: `aoi_number` joins [emsr899-analysis-extent](../emsr899-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR899' selects these rows.
