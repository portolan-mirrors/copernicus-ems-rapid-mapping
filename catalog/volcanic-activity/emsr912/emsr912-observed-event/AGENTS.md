# emsr912-observed-event: agent guide

EMSR912, Volcano eruption in Guatemala (Guatemala), activated 2026-08-05. AOIs: 01 El Fuego.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR912_AOI01_DEL_MONIT01_v1.zip`, `EMSR912_AOI01_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 8
- `product_type`: `DEL` 8
- `event_type`: `2-Volcanic Activity` 8
- `obj_desc`: `Pyroclastic flow` 7; `Ash fall` 1
- `notation`: `Not Applicable` 7; `Deposit` 1
- `det_method`: `Photo-interpretation` 7; `Semi-automatic extraction` 1
- `dmg_src_name`: `COSMO-SkyMed Second Generation` 5; `Legion` 3

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/volcanic-activity/emsr912/emsr912-observed-event/emsr912-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR912](../README.md).
- AOI outlines: `aoi_number` joins [emsr912-analysis-extent](../emsr912-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR912' selects these rows.
