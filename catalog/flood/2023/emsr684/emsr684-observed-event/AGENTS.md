# emsr684-observed-event: agent guide

EMSR684, Flood in Sweden (Sweden), activated 2023-08-15. AOIs: 01 Mora, 05 Marma, 06 Soderfors, 07 Tarnsjo, 08 Sundborn.

Layers `observedEventA` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR684_AOI01_DEL_PRODUCT_v1.zip`, `EMSR684_AOI05_DEL_PRODUCT_v1.zip`, `EMSR684_AOI06_DEL_PRODUCT_v1.zip`, `EMSR684_AOI07_DEL_PRODUCT_v1.zip`, `EMSR684_AOI08_DEL_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 382
- `product_type`: `DEL` 382
- `event_type`: `5-Flood` 382
- `obj_desc`: `Riverine flood` 382
- `notation`: `Flooded area` 382
- `det_method`: `Semi-automatic extraction` 373; `Photo-interpretation` 9
- `dmg_src_name`: `RADARSAT-2` 341; `COSMO-SkyMed` 41

`notation` = `Flooded area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/flood/2023/emsr684/emsr684-observed-event/emsr684-observed-event.parquet')
WHERE "notation" = 'Flooded area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR684](../README.md).
- AOI outlines: `aoi_number` joins [emsr684-analysis-extent](../emsr684-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR684' selects these rows.
