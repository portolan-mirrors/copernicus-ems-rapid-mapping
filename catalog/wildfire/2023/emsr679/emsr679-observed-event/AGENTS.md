# emsr679-observed-event: agent guide

EMSR679, Wildfire in Thessaly region, Greece (Greece), activated 2023-07-27. AOIs: 01 Agios Georgios Feron.

Layers `observedEventA`, `observedEventP`, `observedEventL` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR679_AOI01_DEL_PRODUCT_v1.zip`, `EMSR679_AOI01_FEP_PRODUCT_v1.zip`, `EMSR679_AOI01_GRA_PRODUCT_v2.zip`.

Rows by value:

- `source_layer`: `observedEventA` 6; `observedEventP` 3; `observedEventL` 1
- `product_type`: `DEL` 5; `FEP` 4; `GRA` 1
- `event_type`: `8-Wildfire` 10
- `obj_desc`: `Forest Fire` 10
- `notation`: `Burnt area` 6; `Active Flames` 3; `Fire Fronts` 1
- `det_method`: `Photo-interpretation` 10
- `dmg_src_name`: `GeoEye-1` 6; `Sentinel-3` 4

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2023/emsr679/emsr679-observed-event/emsr679-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR679](../README.md).
- AOI outlines: `aoi_number` joins [emsr679-analysis-extent](../emsr679-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR679' selects these rows.
