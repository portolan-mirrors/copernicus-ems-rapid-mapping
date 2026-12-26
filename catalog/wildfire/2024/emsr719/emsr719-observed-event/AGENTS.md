# emsr719-observed-event: agent guide

EMSR719, Wildfire in Tàrbena, Alicante, Spain (Spain), activated 2024-04-16. AOIs: 01 Tàrbena.

Layers `observedEventA`, `observedEventP` (filter on `source_layer`); [shared caveats](../../../../AGENTS.md).

Products: `EMSR719_AOI01_DEL_PRODUCT_v2.zip`, `EMSR719_AOI01_GRA_PRODUCT_v1.zip`.

Rows by value:

- `source_layer`: `observedEventA` 16; `observedEventP` 2
- `product_type`: `DEL` 15; `GRA` 3
- `event_type`: `8-Wildfire` 18
- `obj_desc`: `Forest Fire` 18
- `notation`: `Burnt area` 16; `Active Flames` 2
- `det_method`: `Semi-automatic extraction` 13; `Photo-interpretation` 5
- `dmg_src_name`: `PlanetScope` 15; `Pleiades-1A-1B` 3

`notation` = `Burnt area` by AOI and product:

```sql
SELECT source_layer, aoi_number, aoi_name, product, count(*) AS n
FROM read_parquet('https://data.source.coop/portolan-mirrors/copernicus-ems-rapid-mapping/wildfire/2024/emsr719/emsr719-observed-event/emsr719-observed-event.parquet')
WHERE "notation" = 'Burnt area'
GROUP BY ALL ORDER BY ALL;
```

- Other families: [EMSR719](../README.md).
- AOI outlines: `aoi_number` joins [emsr719-analysis-extent](../emsr719-analysis-extent/README.md) `areaOfInterestA` rows (one per package: keep one per `aoi_number`).
- All activations: [combined/observed-events](../../../../combined/observed-events/README.md); `activation` = 'EMSR719' selects these rows.
