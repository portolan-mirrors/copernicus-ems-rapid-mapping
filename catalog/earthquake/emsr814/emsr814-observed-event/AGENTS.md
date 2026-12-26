# emsr814-observed-event: agent guide

EMSR814, Earthquake in Guatemala (Guatemala), activated 2025-07-09. AOIs: 03 Santa maria de Jesus, 11 Amatitlan, 12 Palin, 14 Volcan de Agua, 15 Santa maria de Jesus East.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../AGENTS.md).

Products: `EMSR814_AOI03_GRA_PRODUCT_v1.zip`, `EMSR814_AOI11_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_MONIT01_v1.zip`, `EMSR814_AOI12_GRA_MONIT02_v1.zip`, `EMSR814_AOI12_GRA_PRODUCT_v2.zip`, `EMSR814_AOI14_GRA_PRODUCT_v1.zip`, `EMSR814_AOI15_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 796
- `product_type`: `GRA` 796
- `event_type`: `6-Mass Movement` 796
- `obj_desc`: `Landslide` 796
- `notation`: `Not Applicable` 796
- `det_method`: `Photo-interpretation` 796
- `dmg_src_name`: `Pleiades Neo` 573; `WorldView-2` 187; `Pleiades-1A-1B` 36

`notation` = `Not Applicable` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/earthquake/emsr814/emsr814-observed-event/emsr814-observed-event.parquet')
WHERE "notation" = 'Not Applicable'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR814](../README.md).
- AOI outlines: `aoi_number` joins [emsr814-analysis-extent](../emsr814-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../combined/observed-events/README.md); `activation` = 'EMSR814' selects these rows.
